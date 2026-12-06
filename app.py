
from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash
from forms import RegisterForm, LoginForm
from models import db, User, Student
import os
import pandas as pd

app = Flask(__name__, instance_relative_config=True)

app.config['SECRET_KEY'] = os.environ.get(
    'SECRET_KEY', 'dev-key-change-before-submission'
)
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'sqlite:///' + os.path.join(app.instance_path, 'app.db')
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Enable global CSRF protection
csrf = CSRFProtect(app)

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()

        if existing_user:
            flash("Email already registered.")
            return redirect(url_for('register'))

        hashed_pw = generate_password_hash(form.password.data)

        user = User(
            email=form.email.data,
            password=hashed_pw,
            display_name=form.display_name.data
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration successful!")
        return redirect(url_for('login'))

    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()

        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash("Logged in successfully.")
            return redirect(url_for('dashboard'))

        flash("Invalid email or password.")

    return render_template('login.html', form=form)


@app.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.")
    return redirect(url_for('home'))


@app.route('/students')
@login_required
def students():
    student_list = Student.query.order_by(Student.full_name).all()
    return render_template('students.html', students=student_list)


@app.route('/add-student', methods=['POST'])
@login_required
def add_student():
    name = request.form['name']
    email = request.form['email']

    student = Student(full_name=name, email=email)
    db.session.add(student)
    db.session.commit()

    return redirect(url_for('students'))


@app.route('/delete-student/<int:id>')
@login_required
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()

    return redirect(url_for('students'))


@app.route('/dashboard')
@login_required
def dashboard():
    dataset_path = os.path.join(
        app.root_path, 'data', 'cleaned_dataset.csv'
    )
    stats_path = os.path.join(
        app.root_path, 'results', 'overall_statistics.csv'
    )

    try:
        df = pd.read_csv(dataset_path)
        stats_df = pd.read_csv(stats_path)

        required_columns = [
            'model', 'hardware', 'workload',
            'decode_tps', 'output_tokens'
        ]

        preview = df[required_columns].head(5).to_dict('records')
        statistics = stats_df.to_dict('records')

        return render_template(
            'dashboard.html',
            preview=preview,
            total_records=len(df),
            statistics=statistics
        )

    except Exception as e:
        flash(f"Dashboard loading error: {e}")

        return render_template(
            'dashboard.html',
            preview=[],
            total_records=0,
            statistics=[]
        )


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        display_name = request.form.get('display_name', '').strip()

        if not display_name:
            flash("Display name cannot be empty.")
            return redirect(url_for('profile'))

        current_user.display_name = display_name

        image = request.files.get('profile_image')

        if image and image.filename:
            extension = image.filename.rsplit('.', 1)[-1].lower()

            if extension not in ['jpg', 'jpeg', 'png']:
                flash("Only JPG, JPEG, and PNG files are allowed.")
                return redirect(url_for('profile'))

            upload_folder = os.path.join(app.static_folder, 'uploads')
            os.makedirs(upload_folder, exist_ok=True)

            filename = f"user_{current_user.id}.{extension}"
            image.save(os.path.join(upload_folder, filename))
            current_user.image_filename = filename

        db.session.commit()
        flash("Profile updated successfully!")
        return redirect(url_for('profile'))

    return render_template('profile.html', user=current_user)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    os.makedirs(app.instance_path, exist_ok=True)

    with app.app_context():
        db.create_all()

    app.run(debug=True)

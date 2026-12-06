
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, Length

class RegisterForm(FlaskForm):
    display_name = StringField(
        'Display Name',
        validators=[InputRequired(), Length(max=100)]
    )

    email = StringField(
        'Email',
        validators=[InputRequired(), Email(), Length(max=150)]
    )

    password = PasswordField(
        'Password',
        validators=[InputRequired(), Length(min=4, max=50)]
    )

    submit = SubmitField('Register')


class LoginForm(FlaskForm):
    email = StringField(
        'Email',
        validators=[InputRequired(), Email(), Length(max=150)]
    )

    password = PasswordField(
        'Password',
        validators=[InputRequired(), Length(min=4, max=50)]
    )

    submit = SubmitField('Login')

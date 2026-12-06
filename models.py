
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)

    # Additional Exercise 1
    role = db.Column(db.String(20), nullable=False, default='viewer')

    # Additional Exercise 2
    display_name = db.Column(db.String(100), nullable=False, default='User')
    image_filename = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return f'<User {self.email}>'


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)

    def __repr__(self):
        return f'<Student {self.full_name}>'

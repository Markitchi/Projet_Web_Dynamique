"""WTForms for authentication, projects, and applications."""

from flask_wtf import FlaskForm
from wtforms import (
    StringField, PasswordField, TextAreaField, IntegerField, SelectField
)
from wtforms.validators import (
    DataRequired, Email, EqualTo, Length, NumberRange, ValidationError
)
from app.models import User


class LoginForm(FlaskForm):
    """Form for user login."""

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )


class RegisterForm(FlaskForm):
    """Form for new user registration."""

    first_name = StringField(
        "First Name",
        validators=[DataRequired(), Length(min=2, max=64)]
    )
    last_name = StringField(
        "Last Name",
        validators=[DataRequired(), Length(min=2, max=64)]
    )
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=120)]
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6, max=128)]
    )
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo("password")]
    )
    role = SelectField(
        "Role",
        choices=[("student", "Student"), ("teacher", "Teacher")],
        validators=[DataRequired()]
    )

    def validate_email(self, field):
        """Ensure email uniqueness."""
        user = User.query.filter_by(email=field.data).first()
        if user:
            raise ValidationError("This email is already registered.")


class ProjectForm(FlaskForm):
    """Form for creating and editing projects."""

    title = StringField(
        "Title",
        validators=[DataRequired(), Length(min=5, max=200)]
    )
    description = TextAreaField(
        "Description",
        validators=[DataRequired(), Length(min=20, max=5000)]
    )
    max_students = IntegerField(
        "Max Students",
        validators=[DataRequired(), NumberRange(min=1, max=50)]
    )


class ApplicationForm(FlaskForm):
    """Form for student applications."""

    motivation = TextAreaField(
        "Motivation",
        validators=[DataRequired(), Length(min=50, max=3000)]
    )

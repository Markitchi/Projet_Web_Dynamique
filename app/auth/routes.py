"""Authentication routes: login, register, logout."""

from functools import wraps
from flask import render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from app.auth import auth_bp
from app.extensions import db
from app.models import User
from app.forms import LoginForm, RegisterForm
from app.translations import get_text


def teacher_required(f):
    """Decorator to restrict access to teachers only."""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_teacher:
            lang = session.get("lang", "fr")
            flash(get_text("access_denied", lang), "danger")
            return redirect(url_for("main.dashboard"))
        return f(*args, **kwargs)
    return decorated_function


def student_required(f):
    """Decorator to restrict access to students only."""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_student:
            lang = session.get("lang", "fr")
            flash(get_text("access_denied", lang), "danger")
            return redirect(url_for("main.dashboard"))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """Decorator to restrict access to admins only."""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin:
            lang = session.get("lang", "fr")
            flash(get_text("access_denied", lang), "danger")
            return redirect(url_for("main.dashboard"))
        return f(*args, **kwargs)
    return decorated_function


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Handle user login."""
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = LoginForm()
    lang = session.get("lang", "fr")

    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash(get_text("login_success", lang), "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("main.dashboard"))
        flash(get_text("invalid_credentials", lang), "danger")

    return render_template("auth/login.html", form=form)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Handle new user registration."""
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = RegisterForm()
    lang = session.get("lang", "fr")

    if form.validate_on_submit():
        existing = User.query.filter_by(email=form.email.data).first()
        if existing:
            flash(get_text("email_exists", lang), "danger")
            return render_template("auth/register.html", form=form)

        user = User(
            email=form.email.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            role=form.role.data,
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()

        flash(get_text("register_success", lang), "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    """Log out the current user."""
    lang = session.get("lang", "fr")
    logout_user()
    flash(get_text("logout_success", lang), "success")
    return redirect(url_for("main.index"))

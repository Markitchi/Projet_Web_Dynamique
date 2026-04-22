"""Admin routes: dashboard, user management, project oversight."""

from flask import render_template, redirect, url_for, flash, request, session
from flask_login import current_user
from app.admin import admin_bp
from app.extensions import db
from app.models import User, Project, Application
from app.auth.routes import admin_required
from app.translations import get_text


@admin_bp.route("/")
@admin_required
def admin_dashboard():
    """Admin dashboard with platform-wide statistics."""
    total_users = User.query.count()
    total_teachers = User.query.filter_by(role="teacher").count()
    total_students = User.query.filter_by(role="student").count()
    total_projects = Project.query.count()
    total_applications = Application.query.count()

    open_projects = Project.query.filter_by(status="open").count()
    closed_projects = Project.query.filter_by(status="closed").count()
    completed_projects = Project.query.filter_by(status="completed").count()

    pending_apps = Application.query.filter_by(status="pending").count()
    accepted_apps = Application.query.filter_by(status="accepted").count()
    rejected_apps = Application.query.filter_by(status="rejected").count()

    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_apps = Application.query.order_by(
        Application.created_at.desc()
    ).limit(5).all()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_teachers=total_teachers,
        total_students=total_students,
        total_projects=total_projects,
        total_applications=total_applications,
        open_projects=open_projects,
        closed_projects=closed_projects,
        completed_projects=completed_projects,
        pending_apps=pending_apps,
        accepted_apps=accepted_apps,
        rejected_apps=rejected_apps,
        recent_users=recent_users,
        recent_apps=recent_apps,
    )


@admin_bp.route("/users")
@admin_required
def users_list():
    """List all users with management options."""
    page = request.args.get("page", 1, type=int)
    role_filter = request.args.get("role", "", type=str)
    search = request.args.get("search", "", type=str)

    query = User.query

    if role_filter and role_filter in ("student", "teacher", "admin"):
        query = query.filter_by(role=role_filter)

    if search:
        query = query.filter(
            db.or_(
                User.email.ilike(f"%{search}%"),
                User.first_name.ilike(f"%{search}%"),
                User.last_name.ilike(f"%{search}%"),
            )
        )

    pagination = query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=15, error_out=False
    )

    return render_template(
        "admin/users.html",
        users=pagination.items,
        pagination=pagination,
        role_filter=role_filter,
        search=search,
    )


@admin_bp.route("/users/<int:user_id>/change-role", methods=["POST"])
@admin_required
def change_role(user_id):
    """Change a user's role."""
    user = User.query.get_or_404(user_id)
    lang = session.get("lang", "fr")
    new_role = request.form.get("role")

    if new_role in ("student", "teacher", "admin") and user.id != current_user.id:
        user.role = new_role
        db.session.commit()
        flash(get_text("role_updated", lang), "success")
    elif user.id == current_user.id:
        flash(get_text("access_denied", lang), "danger")

    return redirect(url_for("admin.users_list"))


@admin_bp.route("/users/<int:user_id>/toggle-active", methods=["POST"])
@admin_required
def toggle_active(user_id):
    """Activate or deactivate a user account."""
    user = User.query.get_or_404(user_id)
    lang = session.get("lang", "fr")

    if user.id == current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("admin.users_list"))

    user.is_active = not user.is_active
    db.session.commit()

    if user.is_active:
        flash(get_text("user_activated", lang), "success")
    else:
        flash(get_text("user_deactivated", lang), "warning")

    return redirect(url_for("admin.users_list"))


@admin_bp.route("/projects")
@admin_required
def projects_list():
    """List all projects for admin oversight."""
    page = request.args.get("page", 1, type=int)
    status_filter = request.args.get("status", "", type=str)
    search = request.args.get("search", "", type=str)

    query = Project.query

    if status_filter and status_filter in ("open", "closed", "completed"):
        query = query.filter_by(status=status_filter)

    if search:
        query = query.filter(Project.title.ilike(f"%{search}%"))

    pagination = query.order_by(Project.created_at.desc()).paginate(
        page=page, per_page=15, error_out=False
    )

    return render_template(
        "admin/projects.html",
        projects=pagination.items,
        pagination=pagination,
        status_filter=status_filter,
        search=search,
    )


@admin_bp.route("/projects/<int:project_id>/delete", methods=["POST"])
@admin_required
def delete_project(project_id):
    """Admin: delete any project."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")

    db.session.delete(project)
    db.session.commit()
    flash(get_text("admin_delete_project", lang), "success")
    return redirect(url_for("admin.projects_list"))


@admin_bp.route("/projects/<int:project_id>/change-status", methods=["POST"])
@admin_required
def change_project_status(project_id):
    """Admin: change any project's status."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")
    new_status = request.form.get("status")

    if new_status in ("open", "closed", "completed"):
        project.status = new_status
        db.session.commit()
        flash(get_text("project_updated", lang), "success")

    return redirect(url_for("admin.projects_list"))

"""Main routes: landing page and role-based dashboards."""

from flask import render_template, redirect, url_for
from flask_login import login_required, current_user
from app.main import main_bp
from app.models import Project, Application


@main_bp.route("/")
def index():
    """Public landing page."""
    featured_projects = Project.query.filter_by(status="open").order_by(
        Project.created_at.desc()
    ).limit(6).all()
    return render_template("main/index.html", featured_projects=featured_projects)


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """Role-based dashboard."""
    if current_user.is_admin:
        return redirect(url_for("admin.admin_dashboard"))
    if current_user.is_teacher:
        return _teacher_dashboard()
    return _student_dashboard()


def _teacher_dashboard():
    """Render teacher-specific dashboard with statistics."""
    my_projects = Project.query.filter_by(teacher_id=current_user.id).all()
    project_ids = [p.id for p in my_projects]

    total_applications = Application.query.filter(
        Application.project_id.in_(project_ids)
    ).count() if project_ids else 0

    accepted_count = Application.query.filter(
        Application.project_id.in_(project_ids),
        Application.status == "accepted"
    ).count() if project_ids else 0

    pending_count = Application.query.filter(
        Application.project_id.in_(project_ids),
        Application.status == "pending"
    ).count() if project_ids else 0

    recent_apps = Application.query.filter(
        Application.project_id.in_(project_ids)
    ).order_by(Application.created_at.desc()).limit(5).all() if project_ids else []

    return render_template(
        "main/dashboard_teacher.html",
        my_projects=my_projects,
        total_applications=total_applications,
        accepted_count=accepted_count,
        pending_count=pending_count,
        recent_apps=recent_apps,
    )


def _student_dashboard():
    """Render student-specific dashboard with statistics."""
    my_applications = Application.query.filter_by(
        student_id=current_user.id
    ).order_by(Application.created_at.desc()).all()

    sent_count = len(my_applications)
    accepted_count = sum(1 for a in my_applications if a.status == "accepted")
    pending_count = sum(1 for a in my_applications if a.status == "pending")
    rejected_count = sum(1 for a in my_applications if a.status == "rejected")
    available_projects = Project.query.filter_by(status="open").count()

    return render_template(
        "main/dashboard_student.html",
        my_applications=my_applications,
        sent_count=sent_count,
        accepted_count=accepted_count,
        pending_count=pending_count,
        rejected_count=rejected_count,
        available_projects=available_projects,
    )

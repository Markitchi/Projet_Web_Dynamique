"""Application workflow routes: apply, manage candidates, accept/reject."""

from flask import render_template, redirect, url_for, flash, session
from flask_login import login_required, current_user
from app.applications import applications_bp
from app.extensions import db
from app.models import Project, Application
from app.forms import ApplicationForm
from app.auth.routes import teacher_required, student_required
from app.translations import get_text


@applications_bp.route("/projects/<int:project_id>/apply", methods=["POST"])
@student_required
def apply(project_id):
    """Submit an application to a project (students only)."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")
    form = ApplicationForm()

    # Check project is open
    if project.status != "open":
        flash(get_text("project_not_open", lang), "warning")
        return redirect(url_for("projects.detail", project_id=project_id))

    # Check if project is full
    if project.is_full:
        flash(get_text("project_full", lang), "warning")
        return redirect(url_for("projects.detail", project_id=project_id))

    # Check for existing application
    existing = Application.query.filter_by(
        student_id=current_user.id, project_id=project_id
    ).first()
    if existing:
        flash(get_text("already_applied", lang), "info")
        return redirect(url_for("projects.detail", project_id=project_id))

    if form.validate_on_submit():
        application = Application(
            student_id=current_user.id,
            project_id=project_id,
            motivation=form.motivation.data,
        )
        db.session.add(application)
        db.session.commit()
        flash(get_text("application_sent", lang), "success")
        return redirect(url_for("projects.detail", project_id=project_id))

    # If form validation fails, redirect back
    flash(get_text("motivation_label", lang) + " — min 50 chars", "danger")
    return redirect(url_for("projects.detail", project_id=project_id))


@applications_bp.route("/my-applications")
@student_required
def my_applications():
    """List all applications for the current student."""
    apps = Application.query.filter_by(
        student_id=current_user.id
    ).order_by(Application.created_at.desc()).all()
    return render_template("applications/my_applications.html", applications=apps)


@applications_bp.route("/projects/<int:project_id>/candidates")
@teacher_required
def manage_candidates(project_id):
    """View and manage candidates for a project (owner teacher)."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")

    if project.teacher_id != current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("main.dashboard"))

    apps = Application.query.filter_by(
        project_id=project_id
    ).order_by(Application.created_at.desc()).all()

    return render_template(
        "applications/manage.html", project=project, applications=apps
    )


@applications_bp.route("/applications/<int:app_id>/accept", methods=["POST"])
@teacher_required
def accept(app_id):
    """Accept a student application."""
    application = Application.query.get_or_404(app_id)
    project = application.project
    lang = session.get("lang", "fr")

    if project.teacher_id != current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("main.dashboard"))

    application.status = "accepted"
    db.session.commit()

    # Simulated email notification
    flash(get_text("application_accepted", lang), "success")
    return redirect(url_for(
        "applications.manage_candidates", project_id=project.id
    ))


@applications_bp.route("/applications/<int:app_id>/reject", methods=["POST"])
@teacher_required
def reject(app_id):
    """Reject a student application."""
    application = Application.query.get_or_404(app_id)
    project = application.project
    lang = session.get("lang", "fr")

    if project.teacher_id != current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("main.dashboard"))

    application.status = "rejected"
    db.session.commit()

    # Simulated email notification
    flash(get_text("application_rejected", lang), "warning")
    return redirect(url_for(
        "applications.manage_candidates", project_id=project.id
    ))

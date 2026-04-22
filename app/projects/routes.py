"""Project routes: CRUD, search, filter, pagination."""

from flask import render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from app.projects import projects_bp
from app.extensions import db
from app.models import Project, Application
from app.forms import ProjectForm, ApplicationForm
from app.auth.routes import teacher_required
from app.translations import get_text


@projects_bp.route("/")
def list_projects():
    """List all projects with search, filter, and pagination."""
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "", type=str)
    status_filter = request.args.get("status", "", type=str)

    query = Project.query

    if search:
        query = query.filter(Project.title.ilike(f"%{search}%"))

    if status_filter and status_filter in ("open", "closed", "completed"):
        query = query.filter_by(status=status_filter)

    pagination = query.order_by(Project.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False
    )

    return render_template(
        "projects/list.html",
        projects=pagination.items,
        pagination=pagination,
        search=search,
        status_filter=status_filter,
    )


@projects_bp.route("/<int:project_id>")
def detail(project_id):
    """View project details."""
    project = Project.query.get_or_404(project_id)
    form = ApplicationForm()

    # Check if current user has already applied
    already_applied = False
    if current_user.is_authenticated and current_user.is_student:
        existing = Application.query.filter_by(
            student_id=current_user.id, project_id=project_id
        ).first()
        already_applied = existing is not None

    return render_template(
        "projects/detail.html",
        project=project,
        form=form,
        already_applied=already_applied,
    )


@projects_bp.route("/create", methods=["GET", "POST"])
@teacher_required
def create():
    """Create a new project (teachers only)."""
    form = ProjectForm()
    lang = session.get("lang", "fr")

    if form.validate_on_submit():
        project = Project(
            title=form.title.data,
            description=form.description.data,
            max_students=form.max_students.data,
            teacher_id=current_user.id,
        )
        db.session.add(project)
        db.session.commit()
        flash(get_text("project_created", lang), "success")
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template("projects/create.html", form=form)


@projects_bp.route("/<int:project_id>/edit", methods=["GET", "POST"])
@teacher_required
def edit(project_id):
    """Edit a project (owner teacher only)."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")

    if project.teacher_id != current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("projects.list_projects"))

    form = ProjectForm(obj=project)

    if form.validate_on_submit():
        project.title = form.title.data
        project.description = form.description.data
        project.max_students = form.max_students.data
        db.session.commit()
        flash(get_text("project_updated", lang), "success")
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template("projects/edit.html", form=form, project=project)


@projects_bp.route("/<int:project_id>/delete", methods=["POST"])
@teacher_required
def delete(project_id):
    """Delete a project (owner teacher only)."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")

    if project.teacher_id != current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("projects.list_projects"))

    db.session.delete(project)
    db.session.commit()
    flash(get_text("project_deleted", lang), "success")
    return redirect(url_for("projects.list_projects"))


@projects_bp.route("/<int:project_id>/close", methods=["POST"])
@teacher_required
def close(project_id):
    """Close a project for applications (owner teacher only)."""
    project = Project.query.get_or_404(project_id)
    lang = session.get("lang", "fr")

    if project.teacher_id != current_user.id:
        flash(get_text("access_denied", lang), "danger")
        return redirect(url_for("projects.list_projects"))

    project.status = "closed"
    db.session.commit()
    flash(get_text("project_closed", lang), "success")
    return redirect(url_for("projects.detail", project_id=project.id))

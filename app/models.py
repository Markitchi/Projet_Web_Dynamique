"""Database models for User, Project, and Application."""

from datetime import datetime, timezone
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app.extensions import db


class User(UserMixin, db.Model):
    """Represents a platform user (student, teacher, or admin)."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    first_name = db.Column(db.String(64), nullable=False)
    last_name = db.Column(db.String(64), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="student")
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    projects = db.relationship("Project", backref="teacher", lazy="dynamic")
    applications = db.relationship("Application", backref="student", lazy="dynamic")

    def set_password(self, password):
        """Hash and store the password."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify the password against the stored hash."""
        return check_password_hash(self.password_hash, password)

    @property
    def is_teacher(self):
        """Check if user has teacher role."""
        return self.role == "teacher"

    @property
    def is_student(self):
        """Check if user has student role."""
        return self.role == "student"

    @property
    def is_admin(self):
        """Check if user has admin role."""
        return self.role == "admin"

    @property
    def full_name(self):
        """Return the full name of the user."""
        return f"{self.first_name} {self.last_name}"

    def __repr__(self):
        return f"<User {self.email} ({self.role})>"


class Project(db.Model):
    """Represents a project offering created by a teacher."""

    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    teacher_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False, index=True
    )
    max_students = db.Column(db.Integer, nullable=False, default=1)
    status = db.Column(db.String(20), nullable=False, default="open", index=True)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    applications = db.relationship(
        "Application", backref="project", lazy="dynamic",
        cascade="all, delete-orphan"
    )

    @property
    def accepted_count(self):
        """Count number of accepted applications."""
        return self.applications.filter_by(status="accepted").count()

    @property
    def is_full(self):
        """Check if the project has reached its max students."""
        return self.accepted_count >= self.max_students

    @property
    def pending_count(self):
        """Count pending applications."""
        return self.applications.filter_by(status="pending").count()

    def __repr__(self):
        return f"<Project {self.title} ({self.status})>"


class Application(db.Model):
    """Represents a student's application to a project."""

    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False, index=True
    )
    project_id = db.Column(
        db.Integer, db.ForeignKey("projects.id"), nullable=False, index=True
    )
    motivation = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="pending", index=True)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    # Unique constraint: a student can only apply once per project
    __table_args__ = (
        db.UniqueConstraint("student_id", "project_id", name="uq_student_project"),
    )

    def __repr__(self):
        return f"<Application student={self.student_id} project={self.project_id} ({self.status})>"

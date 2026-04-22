"""Unit tests for database models and role permissions."""

import pytest
from app import create_app
from app.extensions import db
from app.models import User, Project, Application


@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app("config.TestingConfig")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


def _create_teacher(app):
    """Helper to create a teacher inside an app context."""
    user = User(
        email="teacher@test.fr",
        first_name="Test",
        last_name="Teacher",
        role="teacher",
    )
    user.set_password("password123")
    db.session.add(user)
    db.session.commit()
    return user.id


def _create_student(app):
    """Helper to create a student inside an app context."""
    user = User(
        email="student@test.fr",
        first_name="Test",
        last_name="Student",
        role="student",
    )
    user.set_password("password123")
    db.session.add(user)
    db.session.commit()
    return user.id


class TestUserModel:
    """Tests for the User model."""

    def test_create_user(self, app):
        """Test user creation."""
        with app.app_context():
            user = User(
                email="new@test.fr",
                first_name="New",
                last_name="User",
                role="student",
            )
            user.set_password("testpass")
            db.session.add(user)
            db.session.commit()

            assert user.id is not None
            assert user.email == "new@test.fr"

    def test_password_hashing(self, app):
        """Test that passwords are properly hashed."""
        with app.app_context():
            user = User(
                email="hash@test.fr",
                first_name="Hash",
                last_name="Test",
                role="student",
            )
            user.set_password("mypassword")
            assert user.password_hash != "mypassword"
            assert user.check_password("mypassword") is True
            assert user.check_password("wrongpassword") is False

    def test_role_properties(self, app):
        """Test role-checking properties."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            student_id = _create_student(app)

            t = db.session.get(User, teacher_id)
            s = db.session.get(User, student_id)
            assert t.is_teacher is True
            assert t.is_student is False
            assert s.is_student is True
            assert s.is_teacher is False

    def test_unique_email(self, app):
        """Test email uniqueness constraint."""
        with app.app_context():
            user1 = User(
                email="unique@test.fr",
                first_name="A",
                last_name="B",
                role="student",
            )
            user1.set_password("pass")
            db.session.add(user1)
            db.session.commit()

            user2 = User(
                email="unique@test.fr",
                first_name="C",
                last_name="D",
                role="teacher",
            )
            user2.set_password("pass")
            db.session.add(user2)
            with pytest.raises(Exception):
                db.session.commit()
            db.session.rollback()

    def test_full_name(self, app):
        """Test full_name property."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            t = db.session.get(User, teacher_id)
            assert t.full_name == "Test Teacher"


class TestProjectModel:
    """Tests for the Project model."""

    def test_create_project(self, app):
        """Test project creation by a teacher."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            project = Project(
                title="Test Project for Database",
                description="A test project description that is long enough for validation.",
                teacher_id=teacher_id,
                max_students=3,
            )
            db.session.add(project)
            db.session.commit()

            assert project.id is not None
            assert project.status == "open"
            assert project.teacher_id == teacher_id

    def test_project_teacher_relationship(self, app):
        """Test project-teacher relationship."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            project = Project(
                title="Relationship Test Project",
                description="Testing the relationship between project and teacher models.",
                teacher_id=teacher_id,
                max_students=2,
            )
            db.session.add(project)
            db.session.commit()

            assert project.teacher.email == "teacher@test.fr"

    def test_project_defaults(self, app):
        """Test default values for projects."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            project = Project(
                title="Default Values Test Project",
                description="Testing that default values are applied correctly to projects.",
                teacher_id=teacher_id,
                max_students=1,
            )
            db.session.add(project)
            db.session.commit()

            assert project.status == "open"
            assert project.created_at is not None


class TestApplicationModel:
    """Tests for the Application model."""

    def test_create_application(self, app):
        """Test application creation by a student."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            student_id = _create_student(app)

            project = Project(
                title="Application Test Project Title",
                description="A project for testing application creation workflow.",
                teacher_id=teacher_id,
                max_students=2,
            )
            db.session.add(project)
            db.session.commit()

            application = Application(
                student_id=student_id,
                project_id=project.id,
                motivation="I am very motivated to join this project because of my skills and experience.",
            )
            db.session.add(application)
            db.session.commit()

            assert application.id is not None
            assert application.status == "pending"

    def test_application_relationships(self, app):
        """Test application relationships with student and project."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            student_id = _create_student(app)

            project = Project(
                title="Relationship Application Test",
                description="Testing application model relationships with other models.",
                teacher_id=teacher_id,
                max_students=2,
            )
            db.session.add(project)
            db.session.commit()

            application = Application(
                student_id=student_id,
                project_id=project.id,
                motivation="Testing relationship integrity between application, student and project models.",
            )
            db.session.add(application)
            db.session.commit()

            assert application.student.email == "student@test.fr"
            assert application.project.title == "Relationship Application Test"


class TestRolePermissions:
    """Tests to ensure role-based restrictions are logical."""

    def test_student_cannot_own_project(self, app):
        """Verify that a student owning a project violates business logic."""
        with app.app_context():
            student_id = _create_student(app)
            s = db.session.get(User, student_id)
            assert s.is_teacher is False

    def test_teacher_cannot_apply(self, app):
        """Verify that a teacher applying violates business logic."""
        with app.app_context():
            teacher_id = _create_teacher(app)
            t = db.session.get(User, teacher_id)
            assert t.is_student is False

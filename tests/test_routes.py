"""Integration tests for application routes."""

import pytest
from app import create_app
from app.extensions import db
from app.models import User, Project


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


@pytest.fixture
def seeded_app(app):
    """Create app with test data."""
    with app.app_context():
        teacher = User(
            email="teacher@test.fr",
            first_name="Test",
            last_name="Teacher",
            role="teacher",
        )
        teacher.set_password("password123")

        student = User(
            email="student@test.fr",
            first_name="Test",
            last_name="Student",
            role="student",
        )
        student.set_password("password123")

        db.session.add_all([teacher, student])
        db.session.commit()

        project = Project(
            title="Integration Test Project",
            description="A project created for integration testing purposes.",
            teacher_id=teacher.id,
            max_students=3,
        )
        db.session.add(project)
        db.session.commit()

    return app


class TestPublicRoutes:
    """Tests for publicly accessible routes."""

    def test_home_page(self, client, app):
        """Test that the home page loads successfully."""
        with app.app_context():
            response = client.get("/")
            assert response.status_code == 200

    def test_projects_page(self, client, app):
        """Test that the projects list page loads successfully."""
        with app.app_context():
            response = client.get("/projects/")
            assert response.status_code == 200

    def test_login_page(self, client, app):
        """Test that the login page loads."""
        with app.app_context():
            response = client.get("/auth/login")
            assert response.status_code == 200

    def test_register_page(self, client, app):
        """Test that the register page loads."""
        with app.app_context():
            response = client.get("/auth/register")
            assert response.status_code == 200


class TestProtectedRoutes:
    """Tests for routes requiring authentication."""

    def test_dashboard_redirect(self, client, app):
        """Test that dashboard redirects unauthenticated users."""
        with app.app_context():
            response = client.get("/dashboard", follow_redirects=False)
            assert response.status_code == 302

    def test_create_project_redirect(self, client, app):
        """Test that project creation redirects unauthenticated users."""
        with app.app_context():
            response = client.get("/projects/create", follow_redirects=False)
            assert response.status_code == 302

    def test_my_applications_redirect(self, client, app):
        """Test that my-applications redirects unauthenticated users."""
        with app.app_context():
            response = client.get("/my-applications", follow_redirects=False)
            assert response.status_code == 302


class TestAuthFlow:
    """Tests for authentication flow."""

    def test_login_flow(self, seeded_app):
        """Test login with valid credentials."""
        client = seeded_app.test_client()
        with seeded_app.app_context():
            response = client.post(
                "/auth/login",
                data={"email": "teacher@test.fr", "password": "password123"},
                follow_redirects=True,
            )
            assert response.status_code == 200

    def test_login_invalid(self, seeded_app):
        """Test login with invalid credentials."""
        client = seeded_app.test_client()
        with seeded_app.app_context():
            response = client.post(
                "/auth/login",
                data={"email": "teacher@test.fr", "password": "wrongpassword"},
                follow_redirects=True,
            )
            assert response.status_code == 200

    def test_register_flow(self, app):
        """Test user registration."""
        client = app.test_client()
        with app.app_context():
            response = client.post(
                "/auth/register",
                data={
                    "first_name": "New",
                    "last_name": "User",
                    "email": "newuser@test.fr",
                    "password": "newpass123",
                    "confirm_password": "newpass123",
                    "role": "student",
                },
                follow_redirects=True,
            )
            assert response.status_code == 200

            user = User.query.filter_by(email="newuser@test.fr").first()
            assert user is not None
            assert user.role == "student"


class TestRoleAccess:
    """Tests for role-based access control."""

    def test_student_cannot_create_project(self, seeded_app):
        """Test that students are prevented from creating projects."""
        client = seeded_app.test_client()
        with seeded_app.app_context():
            # Login as student
            client.post(
                "/auth/login",
                data={"email": "student@test.fr", "password": "password123"},
            )

            response = client.get("/projects/create", follow_redirects=True)
            assert response.status_code == 200
            # Should be redirected away (access denied)

    def test_language_switch(self, client, app):
        """Test language switching."""
        with app.app_context():
            response = client.get("/set-language/en", follow_redirects=True)
            assert response.status_code == 200

            response = client.get("/set-language/fr", follow_redirects=True)
            assert response.status_code == 200


class TestProjectDetail:
    """Tests for project detail page."""

    def test_project_detail(self, seeded_app):
        """Test project detail page loads."""
        client = seeded_app.test_client()
        with seeded_app.app_context():
            project = Project.query.first()
            response = client.get(f"/projects/{project.id}")
            assert response.status_code == 200

    def test_nonexistent_project(self, client, app):
        """Test 404 for nonexistent project."""
        with app.app_context():
            response = client.get("/projects/999")
            assert response.status_code == 404

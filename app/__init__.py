"""Application factory for the University Project Management Platform."""

import os
from flask import Flask, session, request
from app.extensions import db, login_manager, csrf, migrate
from app.models import User
from app.translations import get_text


def create_app(config_class="config.DevelopmentConfig"):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure instance folder exists
    os.makedirs(os.path.join(app.root_path, "..", "instance"), exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    migrate.init_app(app, db)

    # User loader for Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Context processor: make translation function available in all templates
    @app.context_processor
    def inject_translation():
        lang = session.get("lang", "fr")
        return {
            "_": lambda key: get_text(key, lang),
            "current_lang": lang,
        }

    # Language toggle route
    @app.route("/set-language/<lang>")
    def set_language(lang):
        if lang in ("fr", "en"):
            session["lang"] = lang
        return_url = request.referrer or "/"
        from flask import redirect
        return redirect(return_url)

    # Register blueprints
    from app.auth import auth_bp
    from app.main import main_bp
    from app.projects import projects_bp
    from app.applications import applications_bp
    from app.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(applications_bp)
    app.register_blueprint(admin_bp)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app

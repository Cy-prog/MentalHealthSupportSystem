from flask import Flask
from .extensions import db, migrate, jwt, bcrypt, limiter
from .auth.routes import auth_bp
from .moods.routes import moods_bp
from .chat.routes import chat_bp
from .resources.routes import resources_bp
from .admin.routes import admin_bp


def create_app(config_class="app.config.DevConfig"):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    limiter.init_app(app)

    # register blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(moods_bp, url_prefix="/api/v1/moods")
    app.register_blueprint(chat_bp, url_prefix="/api/v1/chat")
    app.register_blueprint(resources_bp, url_prefix="/api/v1/resources")
    app.register_blueprint(admin_bp, url_prefix="/api/v1/admin")

    return app
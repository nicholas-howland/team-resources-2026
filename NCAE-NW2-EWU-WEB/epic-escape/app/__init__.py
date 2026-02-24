from flask import Flask
from flask_bootstrap import Bootstrap
from flask_jwt_extended import JWTManager
from werkzeug.debug import DebuggedApplication
import os, base64

def loadKey(app, filename, default):
    path = os.path.join(app.root_path, '..', filename)
    if os.path.exists(path) and (filename == 'jwt_secret_key.txt' or filename == 'secret_key.txt"'):
        with open(path, 'r') as f:
            return f.read().strip()
    return default #keeping as fallback in case reads break

def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )

    app.config['SECRET_KEY'] = loadKey(app, 'secret_key.txt', 'changeheregameday')
    app.config['UPLOAD_FOLDER'] =  os.path.join(os.path.dirname(__file__), '../static/images')
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB
    app.config['JWT_SECRET_KEY'] = loadKey(app, 'jwt_secret_key.txt', 'changeheregameday')
    app.config['JWT_COOKIE_CSRF_PROTECT'] = True

    bootstrap = Bootstrap(app)
    jwt = JWTManager(app)

    # app.wsgi_app = DebuggedApplication(
    #     app.wsgi_app,
    #     evalex=True,
    #     console_path="/debug"
    # )

    # Database Setup
    from .database import create_tables

    create_tables()

    # Add Routes
    from .routes import (
        auth_bp,
        index_bp,
        account_bp,
        booking_bp,
        package_bp,
        destination_bp,
        search_bp,
        admin_bp,
        contact_bp,
    )

    app.register_blueprint(auth_bp)
    app.register_blueprint(index_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(package_bp)
    app.register_blueprint(destination_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(contact_bp)

    @app.template_filter('b64d')
    def b64d_filter(s):
        try:
            return base64.b64decode(s).decode('utf-8', errors='replace')
        except Exception:
            return '<invalid base64>'
    
    return app

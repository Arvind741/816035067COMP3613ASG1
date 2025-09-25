import os
from flask import Flask, render_template
from flask_cors import CORS

from App.database import init_db
from App.config import load_config
from App.controllers import setup_jwt
from App.views import views, setup_admin

def add_views(app):
    for view in views:
        app.register_blueprint(view)

def create_app(overrides={}):
    app = Flask(__name__, static_url_path='/static')
    load_config(app, overrides)
    CORS(app)

    # Register views and initialize database
    add_views(app)
    init_db(app)

    # Setup JWT and admin interface
    jwt = setup_jwt(app)
    setup_admin(app)

    # Custom unauthorized responses
    @jwt.invalid_token_loader
    def handle_invalid_token(error):
        return render_template('401.html', error=error), 401

    @jwt.unauthorized_loader
    def handle_unauthorized(error):
        return render_template('401.html', error=error), 401

    app.app_context().push()
    return app

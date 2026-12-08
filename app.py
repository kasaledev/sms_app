from flask import Flask, redirect, url_for
from config import Config
from extensions import db, login_manager
import models  # registers User, Contact, etc. so db.create_all() sees them
from sms.routes import sms_bp
from auth.routes import init_auth_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(sms_bp, url_prefix='/sms')
    init_auth_routes(app)

    @app.route('/')
    def home():
        return redirect(url_for('auth.login'))

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)
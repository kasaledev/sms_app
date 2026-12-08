from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user
from models import User
from forms import LoginForm
from extensions import login_manager

auth_bp = Blueprint('auth', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.password == form.password.data:
            login_user(user)
            return redirect(url_for('contacts.list_contacts'))
        flash('Invalid username or password')
    return render_template('login.html', form=form)

@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

def init_auth_routes(app):
    app.register_blueprint(auth_bp, url_prefix='/auth')
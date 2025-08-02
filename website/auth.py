from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import Users, Assets
from . import db  
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, login_required, logout_user, current_user

auth = Blueprint('auth', __name__)

# Login function
@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Check if users already exists
        user = Users.query.filter_by(username=username).first()
        if user:
            # Check validity of credentials
            if check_password_hash(user.password, password):
                flash('Logged in successfully!', category='success')
                login_user(user, remember=True)
                return redirect('/')
            else:
                flash('Incorrect password, try again.', category='error')
        else:
            flash('Username does not exist.', category='error')

    return render_template("login.html", user=current_user)

# Logout function
@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

# Sign-up function
@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirmation = request.form.get('confirmation')

        # Check if credentials were entered
        if not request.form.get("username"):
            flash('Please enter a username', category="error")
        elif not request.form.get("password"):
            flash('Please enter a password', category="error")

        # Check if username already exists
        user = Users.query.filter_by(username=username).first()

        if user:
            flash('Username already exists.', category='error')
        # Check if credentials are valid
        elif len(username) < 8 and len(password) < 8:
            flash('Username and password must be atleast 7 characters.', category='error')
        elif password != confirmation:
            flash('Your passwords dont match.', category='error')
        else:
            new_user = Users(username=username, password=generate_password_hash(confirmation, method='sha256'))
            db.session.add(new_user)
            db.session.commit()
     
            login_user(new_user, remember=True)
            # Set assets to zero for new user
            new_asset = Assets(user_id=current_user.id, total_earnings=0, total_expenses=0, worth=0)
            db.session.add(new_asset)
            db.session.commit()
            flash('Account created!', category='success')
            return redirect('/')

    return render_template("sign-up.html", user=current_user)
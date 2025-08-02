from decimal import Decimal, ROUND_HALF_UP
from flask import Blueprint, render_template ,request, flash
from flask_login import login_required, current_user
from .models import Users, Assets, Transactions
from . import db

views = Blueprint('views', __name__)

def mur(value):
    """Format value as MUR."""
    return f"Rs{value:,.2f}"


@views.route('/')
@login_required
def home():

    # To display current user that is logged in
    currentuser = Users.query.filter_by(id=current_user.id).value(Users.username)
    return render_template("index.html", currentuser=currentuser, user=current_user)


@views.route('/transactions', methods=['GET', 'POST'])
@login_required
def transactions():
     # Transactions function
    if request.method == 'POST':
        earning = request.form.get('amount-in')
        detailsIN = request.form.get('details-in')
        expense = request.form.get('amount-out')
        detailsOUT = request.form.get('details-out')

        if not earning and not expense:
            flash('Please enter either an earning or an expense!', category="error")
        elif earning and not detailsIN:
            flash('Please enter details of the earning', category="error")
        elif expense and not detailsOUT:
            flash('Please enter details of the expense', category="error")
        else:    

            # Update database if user enters earning                   
            if earning:
                new_transaction = Transactions(user_id=current_user.id, amount=earning, details=detailsIN, type='Earning')
                db.session.add(new_transaction)
                db.session.commit()
                assets = Assets.query.filter_by(user_id=current_user.id).first()

                # Create new assets for first transaction
                if not assets:
                    create_assets = Assets(user_id=current_user.id, total_earnings=earning, worth=earning, total_expenses=0.00)
                    db.session.add(create_assets)
                    db.session.commit()
                    flash('First transaction added!', category="success")
                else:
                    db.session.query(Assets).filter(Assets.user_id == current_user.id).update({Assets.total_earnings:earning+Assets.total_earnings},synchronize_session=False)
                    db.session.query(Assets).filter(Assets.user_id == current_user.id).update({Assets.worth:Assets.total_earnings-Assets.total_expenses},synchronize_session=False)
                    db.session.commit()
                    flash('New transaction added!', category="success")

            # Update database if user enters expense
            elif expense:
                new_transaction = Transactions(user_id=current_user.id, amount=expense, details=detailsOUT, type='Expense')
                db.session.add(new_transaction)
                db.session.query(Assets).filter(Assets.user_id == current_user.id).update({Assets.total_expenses:expense+Assets.total_expenses},synchronize_session=False)
                db.session.query(Assets).filter(Assets.user_id == current_user.id).update({Assets.worth:Assets.total_earnings-Assets.total_expenses},synchronize_session=False)
                db.session.commit()
                flash('New transaction added!', category="success")

    currentuser = Users.query.filter_by(id=current_user.id).value(Users.username)
    return render_template("transactions.html", user=current_user, currentuser=currentuser)


# Function to display transaction history
@views.route('/history')
@login_required
def history():
    transactions = Transactions.query.filter_by(user_id=current_user.id).order_by(Transactions.date.desc()).all()
    currentuser = Users.query.filter_by(id=current_user.id).value(Users.username)
    return render_template("history.html", transactions=transactions, user=current_user, currentuser=currentuser)


# Function to display assets
@views.route('/assets')
@login_required
def assets():
    total_earning = '{:,.2f}'.format(Assets.query.filter_by(user_id=current_user.id).value(Assets.total_earnings))
    total_expense = '{:,.2f}'.format(Assets.query.filter_by(user_id=current_user.id).value(Assets.total_expenses))
    worth = '{:,.2f}'.format(Assets.query.filter_by(user_id=current_user.id).value(Assets.worth))
    currentuser = Users.query.filter_by(id=current_user.id).value(Users.username)
    return render_template("assets.html", user=current_user, currentuser=currentuser, total_earning=total_earning, total_expense=total_expense, worth=worth)
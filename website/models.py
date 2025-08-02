from . import db  
from flask_login import UserMixin
from sqlalchemy.sql import func

# Creating database models using sqlalchemy
class Assets(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    total_earnings = db.Column(db.Numeric(precision = 10, scale = 2))
    total_expenses = db.Column(db.Numeric(precision = 10, scale = 2))
    worth = db.Column(db.Numeric(precision = 10, scale = 2))


class Users(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(100), unique=True)
    worth = db.relationship('Assets')


class Transactions(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    details = db.Column(db.String(100))
    amount = db.Column(db.Numeric(precision = 10, scale = 2))
    type = db.Column(db.String)
    date = db.Column(db.DateTime(timezone=True), default=func.now())

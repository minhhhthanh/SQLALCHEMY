from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
 
# cấu hình ORM
class Base(DeclarativeBase):
  pass
 
db = SQLAlchemy(model_class=Base)
 
#--
class User(db.Model):
    __tablename__ = 'users'
   
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(20), nullable=False)
   
    posts= db.relationship('Post', backref='auth', lazy=True)
   
#--
class Post(db.Model):
    __tablename__ = 'posts'
   
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    title = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
   
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
from flask_login import UserMixin
from app1 import db

class User(db.Model, UserMixin):
    __tablename__ = "users"

    uid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50))

    def get_id(self):
        return str(self.uid)

    def __repr__(self):
        return f"<User {self.username}>"
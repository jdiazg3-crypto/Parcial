from infrastructure.db import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(160), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='USER')

    def public(self):
        return {'id': self.id, 'name': self.name, 'email': self.email, 'role': self.role}

class Team(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    stadium = db.Column(db.String(120), nullable=False)
    city = db.Column(db.String(120), nullable=False)

    def public(self):
        return {'id': self.id, 'name': self.name, 'stadium': self.stadium, 'city': self.city}


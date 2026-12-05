import os
from app import app
from infrastructure.db import db
from domain.models import User
from werkzeug.security import generate_password_hash

email = os.environ['ADMIN_EMAIL']
password = os.environ['ADMIN_PASSWORD']
name = os.getenv('ADMIN_NAME', 'Administrador de prueba')

with app.app_context():
    user = User.query.filter_by(email=email).first()
    if user is None:
        user = User(name=name, email=email, role='ADMIN', password_hash=generate_password_hash(password))
        db.session.add(user)
    else:
        user.name, user.role, user.password_hash = name, 'ADMIN', generate_password_hash(password)
    db.session.commit()
    print(f'Administrador listo: {email}')


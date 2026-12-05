from werkzeug.security import generate_password_hash, check_password_hash
from domain.models import User

def create_user(db, data):
    user = User(name=data['name'], email=data['email'], role=data.get('role','USER'), password_hash=generate_password_hash(data['password']))
    db.session.add(user); db.session.commit(); return user

def authenticate(UserModel, email, password):
    user = UserModel.query.filter_by(email=email).first()
    return user if user and check_password_hash(user.password_hash, password) else None


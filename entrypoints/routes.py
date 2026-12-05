from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt
from infrastructure.db import db
from domain.models import User, Team
from application.services import create_user, authenticate

api = Blueprint('api', __name__)

def admin_only():
    return get_jwt().get('role') == 'ADMIN'

@api.get('/health')
def health(): return jsonify({'status':'ok'})

@api.post('/auth/register')
def register():
    data=request.get_json() or {}
    if not all(data.get(k) for k in ('name','email','password')): return jsonify({'error':'name, email and password are required'}),400
    if User.query.filter_by(email=data['email']).first(): return jsonify({'error':'email already exists'}),409
    data['role'] = 'USER'
    return jsonify(create_user(db,data).public()),201

@api.post('/auth/login')
def login():
    data=request.get_json() or {}; user=authenticate(User,data.get('email',''),data.get('password',''))
    if not user: return jsonify({'error':'invalid credentials'}),401
    return jsonify({'access_token':create_access_token(identity=str(user.id), additional_claims={'role':user.role})})

@api.get('/users')
@jwt_required()
def users():
    if not admin_only(): return jsonify({'error':'forbidden'}),403
    return jsonify([u.public() for u in User.query.all()])

@api.put('/users/<int:user_id>')
@jwt_required()
def update_user(user_id):
    if not admin_only(): return jsonify({'error':'forbidden'}),403
    user=User.query.get_or_404(user_id); data=request.get_json() or {}
    for key in ('name','email','role'):
        if key in data: setattr(user,key,data[key])
    db.session.commit(); return jsonify(user.public())

@api.delete('/users/<int:user_id>')
@jwt_required()
def delete_user(user_id):
    if not admin_only(): return jsonify({'error':'forbidden'}),403
    user=User.query.get_or_404(user_id); db.session.delete(user); db.session.commit(); return '',204

@api.post('/teams')
@jwt_required()
def create_team():
    if not admin_only(): return jsonify({'error':'forbidden'}),403
    data=request.get_json() or {}; team=Team(name=data.get('name',''), stadium=data.get('stadium',''), city=data.get('city',''))
    if not all((team.name,team.stadium,team.city)): return jsonify({'error':'name, stadium and city are required'}),400
    db.session.add(team); db.session.commit(); return jsonify(team.public()),201

@api.get('/teams')
def teams(): return jsonify([t.public() for t in Team.query.all()])

@api.get('/teams/<int:team_id>')
def team(team_id):
    item=Team.query.get_or_404(team_id); return jsonify(item.public())

@api.put('/teams/<int:team_id>')
@jwt_required()
def update_team(team_id):
    if not admin_only(): return jsonify({'error':'forbidden'}),403
    item=Team.query.get_or_404(team_id); data=request.get_json() or {}
    for key in ('name','stadium','city'):
        if key in data: setattr(item,key,data[key])
    db.session.commit(); return jsonify(item.public())

@api.delete('/teams/<int:team_id>')
@jwt_required()
def delete_team(team_id):
    if not admin_only(): return jsonify({'error':'forbidden'}),403
    item=Team.query.get_or_404(team_id); db.session.delete(item); db.session.commit(); return '',204


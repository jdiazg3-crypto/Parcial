from flask import Flask
from flask_jwt_extended import JWTManager
from flasgger import Swagger
from config import Config
from infrastructure.db import db
from entrypoints.routes import api

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    JWTManager(app)
    Swagger(app, template={
        'swagger': '2.0',
        'info': {'title': 'Parcial API', 'version': '1.0.0', 'description': 'API de usuarios y equipos de fútbol'},
        'basePath': '/api/v1',
        'schemes': ['https'],
        'securityDefinitions': {
            'Bearer': {'type': 'apiKey', 'name': 'Authorization', 'in': 'header', 'description': 'Escribe: Bearer <JWT>'}
        },
        'paths': {
            '/health': {'get': {'tags': ['Sistema'], 'responses': {'200': {'description': 'Servicio disponible'}}}},
            '/auth/register': {'post': {'tags': ['Autenticación'], 'parameters': [{'in': 'body', 'name': 'body', 'required': True, 'schema': {'type': 'object', 'required': ['name','email','password'], 'properties': {'name': {'type': 'string'}, 'email': {'type': 'string'}, 'password': {'type': 'string'}}}}], 'responses': {'201': {'description': 'Usuario creado'}, '400': {'description': 'Datos inválidos'}}}},
            '/auth/login': {'post': {'tags': ['Autenticación'], 'parameters': [{'in': 'body', 'name': 'body', 'required': True, 'schema': {'type': 'object', 'required': ['email','password'], 'properties': {'email': {'type': 'string'}, 'password': {'type': 'string'}}}}], 'responses': {'200': {'description': 'JWT generado'}, '401': {'description': 'Credenciales inválidas'}}}},
            '/users': {'get': {'tags': ['Usuarios'], 'security': [{'Bearer': []}], 'responses': {'200': {'description': 'Listado de usuarios'}, '403': {'description': 'Sin permisos'}}}},
            '/users/{user_id}': {'put': {'tags': ['Usuarios'], 'security': [{'Bearer': []}], 'parameters': [{'name': 'user_id', 'in': 'path', 'required': True, 'type': 'integer'}, {'in': 'body', 'name': 'body', 'required': True, 'schema': {'type': 'object', 'properties': {'name': {'type': 'string'}, 'email': {'type': 'string'}, 'role': {'type': 'string'}}}}], 'responses': {'200': {'description': 'Usuario actualizado'}}}, 'delete': {'tags': ['Usuarios'], 'security': [{'Bearer': []}], 'parameters': [{'name': 'user_id', 'in': 'path', 'required': True, 'type': 'integer'}], 'responses': {'204': {'description': 'Usuario eliminado'}}}},
            '/teams': {'get': {'tags': ['Equipos'], 'responses': {'200': {'description': 'Listado de equipos'}}}, 'post': {'tags': ['Equipos'], 'security': [{'Bearer': []}], 'parameters': [{'in': 'body', 'name': 'body', 'required': True, 'schema': {'type': 'object', 'required': ['name','stadium','city'], 'properties': {'name': {'type': 'string'}, 'stadium': {'type': 'string'}, 'city': {'type': 'string'}}}}], 'responses': {'201': {'description': 'Equipo creado'}}}},
            '/teams/{team_id}': {'get': {'tags': ['Equipos'], 'parameters': [{'name': 'team_id', 'in': 'path', 'required': True, 'type': 'integer'}], 'responses': {'200': {'description': 'Equipo consultado'}}}, 'put': {'tags': ['Equipos'], 'security': [{'Bearer': []}], 'parameters': [{'name': 'team_id', 'in': 'path', 'required': True, 'type': 'integer'}, {'in': 'body', 'name': 'body', 'required': True, 'schema': {'type': 'object', 'properties': {'name': {'type': 'string'}, 'stadium': {'type': 'string'}, 'city': {'type': 'string'}}}}], 'responses': {'200': {'description': 'Equipo actualizado'}}}, 'delete': {'tags': ['Equipos'], 'security': [{'Bearer': []}], 'parameters': [{'name': 'team_id', 'in': 'path', 'required': True, 'type': 'integer'}], 'responses': {'204': {'description': 'Equipo eliminado'}}}}
        }
    })
    app.register_blueprint(api, url_prefix='/api/v1')
    with app.app_context():
        db.create_all()
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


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
    Swagger(app)
    app.register_blueprint(api, url_prefix='/api/v1')
    with app.app_context():
        db.create_all()
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


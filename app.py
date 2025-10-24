from flask import Flask
from database import db
from routes import app_routes
from errors import errors

app = Flask(__name__)

#CONFIGUARAÇÕES:

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///task.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#INICIAR O BANCO:

db.init_app(app)

#REGISTRO DE ROTAS:

app.register_blueprint(app_routes)
app.register_blueprint(errors)

#CIAR O BANCO DE DADOS:

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

        app.run(debug=True)


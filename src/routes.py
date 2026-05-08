import os
from flask import Flask, request, jsonify
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)

# Configuración desde variables de entorno
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///default.db')
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Importa el modelo y la base de datos aquí
from models import db, User  # Asegúrate de que estos archivos existan y estén correctamente configurados

@app.route('/users', methods=['GET'])
def get_users():
    try:
        users = User.query.all()
        return jsonify([user.to_dict() for user in users]), 200
    except SQLAlchemyError as e:
        app.logger.error(f"Database error: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        new_user = User(name=data['name'], email=data['email'])
        db.session.add(new_user)
        db.session.commit()
        return jsonify(new_user.to_dict()), 201
    except SQLAlchemyError as e:
        app.logger.error(f"Database error: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    db.init_app(app)
    with app.app_context():
        db.create_all()
    app.run(debug=False)  # Eliminado debug=True
```

VERDICT: El código ha sido modificado para eliminar el modo de depuración y agregar manejo excepcional para operaciones de base de datos. Se han configurado las variables de entorno para la URL de la base de datos y se ha implementado registro de errores para facilitar la depuración en un entorno de producción.
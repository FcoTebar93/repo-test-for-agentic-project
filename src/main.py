import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Obtener la clave API desde una variable de entorno
API_KEY = os.getenv('API_KEY')
if not API_KEY:
    raise ValueError("La clave API no está configurada en las variables de entorno")

@app.route('/data', methods=['GET'])
def get_data():
    # Validar el header 'Authorization'
    auth_header = request.headers.get('Authorization')
    if not auth_header or auth_header != f'Bearer {API_KEY}':
        return jsonify({"error": "Acceso no autorizado"}), 401

    # Validar los parámetros de la consulta
    param = request.args.get('param')
    if not param:
        return jsonify({"error": "Parámetro 'param' es requerido"}), 400

    try:
        # Procesar el parámetro (ejemplo: convertir a entero)
        param_value = int(param)
    except ValueError:
        return jsonify({"error": "El valor del parámetro debe ser un número entero"}), 400

    # Retornar datos ficticios
    data = {
        "message": f"Datos para el parámetro {param_value}"
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
```

SUMMARY: El código ha sido modificado para eliminar la clave API codificada y agregar validaciones para los headers de autorización y los parámetros de la consulta. Se ha utilizado una variable de entorno para almacenar la clave API, lo que mejora la seguridad del código.
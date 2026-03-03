import os
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv


load_dotenv()
print("DATABASE_URL:", os.getenv("DATABASE_URL"))

app = Flask(__name__)

# Configuración PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# Modelo Profesores
class Profesor(db.Model):
    __tablename__ = 'profesores'

    RFC = db.Column(db.String, primary_key=True)
    nombre = db.Column(db.String)
    ap_paterno = db.Column(db.String)
    ap_materno = db.Column(db.String)

# Obtener todos los profesores
@app.route('/profesores', methods=['GET'])
def get_profesores():
    profesores = Profesor.query.all()
    lista_profesores = []

    for profesor in profesores:
        lista_profesores.append({
            'RFC': profesor.RFC,
            'nombre': profesor.nombre,
            'ap_paterno': profesor.ap_paterno,
            'ap_materno': profesor.ap_materno
        })

    return jsonify(lista_profesores)


# Obtener profesor por RFC
@app.route('/profesores/<string:RFC>', methods=['GET'])
def get_profesor(RFC):
    profesor = db.session.get(Profesor, RFC)

    if profesor is None:
        return jsonify({'msg': 'Profesor no encontrado'}), 404

    return jsonify({
        'RFC': profesor.RFC,
        'nombre': profesor.nombre,
        'ap_paterno': profesor.ap_paterno,
        'ap_materno': profesor.ap_materno
    })


# Insertar profesor
@app.route('/profesores', methods=['POST'])
def insert_profesor():

    data = request.get_json()

    if not data:
        return jsonify({'msg': 'JSON inválido'}), 400

    nuevo_profesor = Profesor(
        RFC=data['RFC'],
        nombre=data['nombre'],
        ap_paterno=data['ap_paterno'],
        ap_materno=data['ap_materno']
    )

    db.session.add(nuevo_profesor)
    db.session.commit()

    return jsonify({'msg': 'Profesor agregado correctamente'})

# Actualizar profesor
@app.route('/profesores/<string:RFC>', methods=['PUT'])
def update_profesor(RFC):

    profesor = db.session.get(Profesor, RFC)

    if profesor is None:
        return jsonify({'msg': 'Profesor no encontrado'}), 404

    data = request.get_json()

    if "nombre" in data:
        profesor.nombre = data['nombre']
    if "ap_paterno" in data:
        profesor.ap_paterno = data['ap_paterno']
    if "ap_materno" in data:
        profesor.ap_materno = data['ap_materno']

    db.session.commit()

    return jsonify({'msg': 'Profesor actualizado correctamente'})


# Eliminar profesor
@app.route('/profesores/<string:RFC>', methods=['DELETE'])
def delete_profesor(RFC):

    profesor = db.session.get(Profesor, RFC)

    if profesor is None:
        return jsonify({'msg': 'Profesor no encontrado'}), 404

    db.session.delete(profesor)
    db.session.commit()

    return jsonify({'msg': 'Profesor eliminado correctamente'})


if __name__ == '__main__':
    app.run(debug=True)
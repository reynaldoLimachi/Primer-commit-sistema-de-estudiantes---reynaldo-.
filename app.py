from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bienvenido al sistema de estudiantes."

@app.route("/curso")
def acerca():
    return jsonify({
        "curso": "Gestion de Estudiantes",
        "semestre": "II-2025",
        "estudiantes": "Reynaldo Limachi Iquiapaza"
    })

# Lista inicial de estudiantes
estudiantes = [
    {"id": 1, "nombre": "Ana Flores", "carrera": "Auditoría"},
    {"id": 2, "nombre": "Luis Loza", "carrera": "Sistemas"},
    {"id": 3, "nombre": "Marta Pinto", "carrera": "Derecho"}
]

# Obtener todos los estudiantes
@app.route("/estudiantes", methods=["GET"])
def obtener_estudiantes():
    return jsonify(estudiantes)

# Obtener un estudiante por id
@app.route("/estudiantes/<int:id>", methods=["GET"])
def obtener_estudiante(id):
    for estudiante in estudiantes:
        if estudiante["id"] == id:
            return jsonify(estudiante)
    return jsonify({"error": "Estudiante no encontrado"}), 404

# Insertar un nuevo estudiante
@app.route("/estudiantes", methods=["POST"])
def agregar_estudiante():
    nuevo = request.get_json()
    if not nuevo or "nombre" not in nuevo or "carrera" not in nuevo:
        return jsonify({"error": "Datos inválidos"}), 400

    nuevo_id = max([e["id"] for e in estudiantes]) + 1 if estudiantes else 1
    estudiante = {
        "id": nuevo_id,
        "nombre": nuevo["nombre"],
        "carrera": nuevo["carrera"]
    }
    estudiantes.append(estudiante)
    return jsonify({"mensaje": "Estudiante agregado correctamente"}), 201

# Eliminar un estudiante por id
@app.route("/estudiantes/<int:id>", methods=["DELETE"])
def eliminar_estudiante(id):
    for estudiante in estudiantes:
        if estudiante["id"] == id:
            estudiantes.remove(estudiante)
            return jsonify({"mensaje": f"Estudiante con id {id} eliminado correctamente"})
    return jsonify({"error": "Estudiante no encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
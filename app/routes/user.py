from flask import Blueprint, request, jsonify
from app.database import get_db_connection

user_bp = Blueprint('user', __name__, url_prefix='/users')


# GET todos los usuarios
@user_bp.route("/", methods=["GET"])
def get_users():
    db = get_db_connection()
    users = db.execute("SELECT * FROM users;").fetchall()
    return jsonify([dict(u) for u in users])


# GET usuario por ID
@user_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    db = get_db_connection()
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    if user is None:
        return jsonify({"error": "Usuario no encontrado"}), 404

    return jsonify(dict(user))


# POST crear usuario
@user_bp.route("/", methods=["POST"])
def create_user():
    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    db = get_db_connection()
    db.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (username, email, password)
    )
    db.commit()

    return jsonify({"message": "Usuario creado"}), 201


# PUT actualizar usuario
@user_bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()

    db = get_db_connection()
    db.execute(
        "UPDATE users SET username = ?, email = ?, password = ? WHERE id = ?",
        (data.get("username"), data.get("email"), data.get("password"), user_id)
    )
    db.commit()

    return jsonify({"message": "Usuario actualizado"})


# DELETE eliminar usuario
@user_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    db = get_db_connection()
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()

    return jsonify({"message": "Usuario eliminado"})
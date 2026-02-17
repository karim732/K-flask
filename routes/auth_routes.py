from flask import Blueprint, request, jsonify
from database.db import db
from sqlalchemy import text
from models.user import User
from extensions import bcrypt
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    # Debug query
    # result = db.session.execute(text("SELECT * FROM users;"))
    # print(result)
    # for row in result:
    #     print(row)
    user = User.query.filter_by(username= data.get("username")).first()
    if user and bcrypt.check_password_hash(user.password, data.get("password")):
        return jsonify({"success": True, "message": "Login success"}), 200

    return jsonify({"success": False, "message": "Invalid Credentials"}), 401

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    user = User.query.filter_by(username= data.get("username")).first()
    if not user:
        hashed_pw = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")
        user = User(
        email=data.get("email", 'shaik@example.com'),
        name= data.get("name",'shaik'),
        username=data["username"],
        password=hashed_pw
    )

        db.session.add(user)
        db.session.commit()
        return jsonify({"success": True, "message": "Registered successfully"}), 200
        
    return jsonify({"success": False, "message": "User already exists"}), 401
from flask import Blueprint, request, jsonify
from database.db import db
from sqlalchemy import text
from models.user import User
from extensions import bcrypt
from flask_jwt_extended import (
    create_access_token,
    # jwt_required,
    get_jwt_identity,
    set_access_cookies,
    unset_jwt_cookies
)
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    user = User.query.filter_by(username= data.get("username")).first()
    if user and bcrypt.check_password_hash(user.password, data.get("password")):
        token = create_access_token(identity=user.id)
        response = jsonify({"success": True, "message": "Login success","user":{"username":user.username}})
        # response.set_cookie("access_token",
        #                         token,
        #                         httponly=True,
        #                         secure=False,
        #                         samesite="None",
        #                         max_age=3600)
        # 🔐 Automatically sets JWT cookie
        set_access_cookies(response, token)
        return response, 200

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

@auth_bp.route("/logout", methods=["POST"])
def logout():
    try:
        response = jsonify({"success": True,"message": "Logged out"})

        # response.delete_cookie("access_token", 
        #     path="/",         
        #     httponly=True,    
        #     samesite="Noe",   
        #     secure=False )
        # 🧹 Automatically removes all JWT cookies
        unset_jwt_cookies(response)


        return response, 200
    except Exception as e:
        return jsonify({"success": False,"msg": str(e) or "error while logging out"}), 400
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .schemas import RegisterSchema, LoginSchema, UserOutSchema
from .services import create_user, verify_user
from ..models import User


auth_bp = Blueprint("auth", _name_)


@auth_bp.post("/register")
def register():
    payload = request.get_json() or {}
    data = RegisterSchema().load(payload)
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "Email already registered"}), 400
    user = create_user(data["email"], data["password"], data.get("name"))
    return UserOutSchema().dump(user), 201


@auth_bp.post("/login")
def login():
    payload = request.get_json() or {}
    data = LoginSchema().load(payload)
    user = verify_user(data["email"], data["password"]) 
    if not user:
        return jsonify({"error": "Invalid email or password"}), 401
    token = create_access_token(identity=user.id)
    return jsonify({"access_token": token, "user": UserOutSchema().dump(user)})


@auth_bp.get("/me")
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return UserOutSchema().dump(user)

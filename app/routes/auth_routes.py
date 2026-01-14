from flask import Blueprint, request, redirect
from app.models.user import create_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    create_user(
        request.form["name"],
        request.form["email"],
        request.form["password"]
    )
    return "User Registered"

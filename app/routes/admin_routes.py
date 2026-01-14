from flask import Blueprint, request
from app.models.book import add_book, delete_book

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/add_book", methods=["POST"])
def add():
    add_book(
        request.form["title"],
        request.form["author"],
        request.form["price"],
        request.form["stock"]
    )
    return "Book Added"

@admin_bp.route("/delete_book", methods=["POST"])
def delete():
    delete_book(request.form["book_id"])
    return "Book Deleted"

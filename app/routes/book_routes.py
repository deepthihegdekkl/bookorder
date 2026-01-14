from flask import Blueprint, jsonify
from app.models.book import get_all_books

book_bp = Blueprint("books", __name__)

@book_bp.route("/books")
def books():
    return jsonify(get_all_books())


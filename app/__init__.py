from flask import Flask
from app.routes.auth_routes import auth_bp
from app.routes.book_routes import book_bp
from app.routes.order_routes import order_bp
from app.routes.admin_routes import admin_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = "secret"

    app.register_blueprint(auth_bp)
    app.register_blueprint(book_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(admin_bp)

    return app


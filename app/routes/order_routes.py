from flask import Blueprint, request
from app.models.order import create_order
from app.models.order_details import add_order_detail
from app.models.payment import make_payment

order_bp = Blueprint("orders", __name__)

@order_bp.route("/order", methods=["POST"])
def place_order():
    order_id = create_order(request.form["user_id"], request.form["total"])
    add_order_detail(
        order_id,
        request.form["book_id"],
        request.form["quantity"],
        request.form["price"]
    )
    make_payment(order_id, "COD")
    return "Order Placed Successfully"

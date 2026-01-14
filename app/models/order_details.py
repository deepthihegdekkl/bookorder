from app.utils.db import get_db_connection

def add_order_detail(order_id, book_id, quantity, price):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO order_details (order_id, book_id, quantity, price) VALUES (%s,%s,%s,%s)",
        (order_id, book_id, quantity, price)
    )
    conn.commit()
    conn.close()

from app.utils.db import get_db_connection

def make_payment(order_id, method):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO payments (order_id, payment_method, status) VALUES (%s,%s,'SUCCESS')",
        (order_id, method)
    )
    conn.commit()
    conn.close()

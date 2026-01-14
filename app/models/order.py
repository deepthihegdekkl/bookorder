from app.utils.db import get_db_connection

def create_order(user_id, total):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO orders (user_id, total_amount) VALUES (%s,%s)",
        (user_id, total)
    )
    conn.commit()
    order_id = cursor.lastrowid
    conn.close()
    return order_id

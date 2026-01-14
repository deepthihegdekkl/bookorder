from app.utils.db import get_db_connection

def add_book(title, author, price, stock):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, price, stock) VALUES (%s,%s,%s,%s)",
        (title, author, price, stock)
    )
    conn.commit()
    conn.close()

def get_all_books():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    conn.close()
    return books

def update_stock(book_id, stock):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE books SET stock=%s WHERE id=%s",
        (stock, book_id)
    )
    conn.commit()
    conn.close()

def delete_book(book_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id=%s", (book_id,))
    conn.commit()
    conn.close()

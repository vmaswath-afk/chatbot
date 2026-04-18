import bcrypt
from db import get_connection

def register_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    cursor.execute(query, (username, hashed.decode()))

    conn.commit()
    conn.close()


def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT password FROM users WHERE username=%s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()

    conn.close()

    if result and bcrypt.checkpw(password.encode(), result[0].encode()):
        return True

    return False
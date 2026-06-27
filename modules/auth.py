import hashlib
from database.db import get_connection


def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def register_user(
        username,
        password,
        member_type):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM users
        WHERE username=%s
        """,
        (username,)
    )

    if cursor.fetchone():
        conn.close()
        return False, "Username sudah digunakan"

    password_hash = hash_password(password)

    cursor.execute(
        """
        INSERT INTO users
        (
            username,
            password,
            role,
            member_type
        )
        VALUES
        (%s,%s,'customer',%s)
        """,
        (
            username,
            password_hash,
            member_type
        )
    )

    conn.commit()
    conn.close()

    return True, "Registrasi berhasil"


def login_user(username, password):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    password_hash = hash_password(password)

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE username=%s
        AND password=%s
        """,
        (
            username,
            password_hash
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user

def count_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM users
        WHERE role='customer'
        """
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total
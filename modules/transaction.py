from database.db import get_connection


def create_transaction(
        user_id,
        product_id,
        qty,
        total_belanja,
        voucher_status,
        diskon_persen,
        total_bayar):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO transactions
        (
            user_id,
            product_id,
            qty,
            total_belanja,
            voucher_status,
            diskon_persen,
            total_bayar
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            user_id,
            product_id,
            qty,
            total_belanja,
            voucher_status,
            diskon_persen,
            total_bayar
        )
    )

    conn.commit()
    conn.close()


def get_user_transactions(user_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT
            t.*,
            p.nama_produk
        FROM transactions t
        JOIN products p
            ON t.product_id = p.id
        WHERE t.user_id = %s
        ORDER BY t.id DESC
        """,
        (user_id,)
    )

    data = cursor.fetchall()

    conn.close()

    return data

def get_all_transactions():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT
            t.*,
            u.username,
            p.nama_produk
        FROM transactions t
        JOIN users u
            ON t.user_id = u.id
        JOIN products p
            ON t.product_id = p.id
        ORDER BY t.id DESC
        """
    )

    data = cursor.fetchall()

    conn.close()

    return data

def count_transactions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM transactions"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total

def total_revenue():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
        IFNULL(SUM(total_bayar),0)
        FROM transactions
        """
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total
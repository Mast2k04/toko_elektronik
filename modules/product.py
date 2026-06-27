from database.db import get_connection

def add_product(
        nama_produk,
        kategori,
        harga,
        stok,
        image_path):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO products
        (
            nama_produk,
            kategori,
            harga,
            stok,
            image_path
        )
        VALUES
        (%s,%s,%s,%s,%s)
        """,
        (
            nama_produk,
            kategori,
            harga,
            stok,
            image_path
        )
    )

    conn.commit()
    conn.close()


def get_products():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM products
        ORDER BY id DESC
        """
    )

    products = cursor.fetchall()

    conn.close()

    return products


def delete_product(product_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM products
        WHERE id=%s
        """,
        (product_id,)
    )

    conn.commit()
    conn.close()

def reduce_stock(product_id, qty):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE products
        SET stok = stok - %s
        WHERE id = %s
        """,
        (
            qty,
            product_id
        )
    )

    conn.commit()
    conn.close()

def count_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM products"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total
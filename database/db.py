import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def get_products():
    connect = get_connection()
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()
    connect.close()
    return data

def add_product(name,category,brand,price,warranty,description):
    conn=get_connection()
    cursor=conn.cursor()
    sql="""
    INSERT INTO products
    (name,category,brand,price,warranty,description)
    VALUES(%s,%s,%s,%s,%s,%s)
    """
    cursor.execute(sql,
    (name,category,brand,price,warranty,description))
    conn.commit()
    conn.close()


def get_product(id):
    conn=get_connection()
    cursor=conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM products WHERE id=%s",
        (id,)
    )
    product=cursor.fetchone()
    conn.close()
    return product


def update_product(id,name,category,brand,
                   price,warranty,description):
    conn=get_connection()
    cursor=conn.cursor()
    sql="""
    UPDATE products
    SET
    name=%s,
    category=%s,
    brand=%s,
    price=%s,
    warranty=%s,
    description=%s
    WHERE id=%s
    """
    cursor.execute(sql,
    (name,category,brand,
     price,warranty,description,id))
    conn.commit()
    conn.close()

def delete_product(id):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(
        "DELETE FROM products WHERE id=%s",
        (id,)
    )
    conn.commit()
    conn.close()


def search_products(keyword):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = """
    SELECT *
    FROM products
    WHERE
        name LIKE %s
        OR category LIKE %s
    """
    value = "%" + keyword + "%"

    cursor.execute(sql, (value, value))
    data = cursor.fetchall()
    conn.close()
    return data

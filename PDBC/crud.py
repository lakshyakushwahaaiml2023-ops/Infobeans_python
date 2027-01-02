from db import get_connection
import mysql.connector

def insert_data():
    con = None
    cursor = None

    try:
        con = get_connection()
        if con is not None:
            p_name = input("Enter product name: ")
            price = int(input("Enter Price: "))
            cat_id = int(input("ENter category ID: "))
            sql = "insert into product(product_name, price, category_id) values(%s, %s, %s)"
            cursor = con.cursor()
            cursor.execute(sql, (p_name, price, cat_id))
            con.commit()
            print(f"Record Inserted...{cursor.rowcount}")

    except mysql.connector.Error as e:
        if con is not None:
            con.rollback()

    finally:
        if cursor is not None:
            cursor.close()
        if con is not None:
            con.close()

insert_data()



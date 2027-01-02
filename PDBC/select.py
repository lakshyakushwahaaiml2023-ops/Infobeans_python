import mysql.connector
from db2 import get_pool

def show_data():
    try:
        with get_pool().get_connection() as con:
            with con.cursor() as cursor:
                sql = "select * from product"
                cursor.execute(sql)
                rows = cursor.fetchall()
                return rows

    except mysql.connector.Error as e:
        print(e)

data = show_data()

for item in data:
    print(item)
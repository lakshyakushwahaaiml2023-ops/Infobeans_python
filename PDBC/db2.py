import mysql.connector.pooling

def get_pool():
    pool = None

    try:
        pool = mysql.connector.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            host="localhost",
            user="root",
            password="root123",
            database="assignment2"
        )

    except mysql.connector.Error as e:
        print(e)
        return None

    return pool

    
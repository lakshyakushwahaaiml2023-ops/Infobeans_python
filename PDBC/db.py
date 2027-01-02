import mysql.connector

def get_connection():
    con = None
    try:
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root123",
            database="assignment2"
        )
    except mysql.connector.Error as e:
        print("Error while connecting to MySQL", e)
        return None

    return con

print("database connected successfully")
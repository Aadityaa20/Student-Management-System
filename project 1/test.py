import mysql.connector

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="12345",
        database="studentdb"
    )

    print("Connected Successfully!")

except Exception as e:
    print("Error:", e)
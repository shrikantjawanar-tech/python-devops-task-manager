from database import get_db_connection

try:
    connection = get_db_connection()

    if connection.is_connected():
        print("SUCCESS: Connected to MySQL database!")

    connection.close()

except Exception as error:
    print("ERROR:", error)
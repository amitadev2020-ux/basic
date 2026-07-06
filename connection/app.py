import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        database="fluncerhub",
        user="postgres",
        password="postgres",
        port="5432"
    )

    print("Database connected successfully ✅")

    cursor = connection.cursor()

    cursor.execute("SELECT current_database();")

    result = cursor.fetchone()

    print("Connected Database:", result[0])

    cursor.close()
    connection.close()

    print("Connection closed")

except Exception as error:
    print("Error while connecting to PostgreSQL")
    print(error)
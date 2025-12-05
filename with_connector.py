import mysql.connector

my_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="python_test",
    connection_timeout=3
)

my_cursor = my_db.cursor()
my_cursor.execute("SELECT * FROM menudb")

result = my_cursor.fetchall()
for row in result:
    print(row)



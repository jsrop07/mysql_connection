import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="python_test"
)

cursor = connection.cursor()

sql = "UPDATE users SET email = %s WHERE name = %s"
values = ("new_encore@encore.com", "Encore")

cursor.execute(sql, values)
connection.commit()

print(f'{cursor.rowcount} row updated.')

cursor.close()
connection.close()
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="python_test"
)

cursor = connection.cursor()

sql = "delete from users where name = %s"
values = ("Encore",)

cursor.execute(sql, values)
connection.commit()

print(f'{cursor.rowcount} row deleted.')

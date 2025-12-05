import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="python_test"
)

cursor = connection.cursor()

sql = "SELECT * FROM users"
cursor.execute(sql)

result = cursor.fetchall()

print("--- Users Table Data ---")
for row in result:
    print(row)
print("------------------------")

cursor.close()
connection.close()

import mysql.connector

db = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Test@123',
        database='Electronics'
)

cursor = db.cursor()

cursor.execute("select * from customer")

for x in cursor:
    print(x)

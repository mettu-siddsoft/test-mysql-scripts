import mysql.connector
try:
    connection = mysql.connector.connect(host='localhost',
                                         database='electronics',
                                         user='root',
                                         password='Test@123')

    cursor = connection.cursor()
    sql_update_query = """Update Laptop set Name = %s, Price = %s where id = %s"""
    name = "HP Pavilion"
    price = 22000
    laptop_id = 4
    input_data = (name, price, laptop_id)
    cursor.execute(sql_update_query, input_data)
    connection.commit()
    print("Multiple columns updated successfully ")
except mysql.connector.Error as error:
    print("Failed to update columns of table: {}".format(error))
finally:
    if connection.is_connected():
        connection.close()
        print("MySQL connection is closed")

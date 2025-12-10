import mysql.connector
try:
    connection = mysql.connector.connect(host='localhost',
                                         database='electronics',
                                         user='root',
                                         password='Test@123')
    cursor = connection.cursor()
    sql_update_query = """Update Laptop set Price = %s where id = %s"""

    # multiple records to be updated in tuple format
    records_to_update = [(30000, 3), (27500, 4)]
    cursor.executemany(sql_update_query, records_to_update)
    connection.commit()
    print(cursor.rowcount, "Records of a laptop table updated successfully")
except mysql.connector.Error as error:
    print("Failed to update records to database: {}".format(error))
finally:
    if connection.is_connected():
        connection.close()
        print("MySQL connection is closed")

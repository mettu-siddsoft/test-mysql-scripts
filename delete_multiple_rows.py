import mysql.connector
try:
    connection = mysql.connector.connect(host='localhost',
                                         database='electronics',
                                         user='root',
                                         password='Test@123')
    cursor = connection.cursor()
    sql_delete_query = """Delete from Laptop where id = %s"""
    records_to_delete = [(6,), (5,)]
    cursor.executemany(sql_delete_query, records_to_delete)
    connection.commit()
    print(cursor.rowcount, " Record Deleted successfully")
except mysql.connector.Error as error:
    print("Failed to Delete records from MySQL table: {}".format(error))
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")

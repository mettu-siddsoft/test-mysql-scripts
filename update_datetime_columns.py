from datetime import datetime
import mysql.connector
try:
    connection = mysql.connector.connect(host='localhost',
                                         database='electronics',
                                         user='root',
                                         password='Test@123')
    cursor = connection.cursor()
    sql_update_query = """Update Laptop set Purchase_date = %s where id = %s"""

    current_date = datetime.now()
    formatted_date = current_date.strftime('%Y-%m-%d %H:%M:%S')
    laptop_id = 2
    input_data = (formatted_date, laptop_id)
    cursor.execute(sql_update_query, input_data)
    connection.commit()
    print("Purchased Date Updated successfully ")
except mysql.connector.Error as error:
    connection.rollback()
    print("Failed to update purchased date {}".format(error))
finally:
    if connection.is_connected():
        connection.close()
        print("connection is closed")

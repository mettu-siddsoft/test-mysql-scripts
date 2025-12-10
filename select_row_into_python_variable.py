import mysql.connector
try:
    connection = mysql.connector.connect(host='localhost',
                                         database='electronics',
                                         user='root',
                                         password='Test@123')
    sql_Query = "select price from laptop where id =%s"
    tb_id = (1,)
    cursor = connection.cursor()
    cursor.execute(sql_Query, tb_id)
    record = cursor.fetchone()
    # selecting column value into variable
    price = float(record[0])
    print("Laptop price is : ", price)
except mysql.connector.Error as error:
    print("Failed to get record from database: {}".format(error))
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")
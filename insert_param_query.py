import mysql.connector

def insert_varibles_into_table(name, price, purchase_date):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='Electronics',
                                             user='root',
                                             password='Test@123')
        cursor = connection.cursor()
        mysql_insert_query = """INSERT INTO Laptop (Name, Price, Purchase_date) 
                                VALUES (%s, %s, %s) """

        record = (name, price, purchase_date)
        cursor.execute(mysql_insert_query, record)
        connection.commit()
        print("Record inserted successfully into Laptop table")

    except mysql.connector.Error as error:
        print("Failed to insert into MySQL table {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")


insert_varibles_into_table( 'Area 51M', 6999, '2019-04-14')
insert_varibles_into_table( 'MacBook Pro', 2499, '2019-06-20')

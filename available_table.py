import mysql.connector
connection = mysql.connector.connect(
    host="zephyr.proxy.rlwy.net",
    port=45048,
    user="root",
    password="uIuVvrvvZeCJdxMQRQXEZIpxWhazphZV",
    database="railway",
)
cursor = connection.cursor()                                                                                
sql = """ CREATE TABLE available_artist_ids (
    artist_id INT PRIMARY KEY)"""
cursor.execute(sql)
connection.commit()
print("Table created successfully!")
cursor.close()
connection.close()
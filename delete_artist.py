import mysql.connector
artist_id = int(input("Enter the artist's ID: "))

connection = mysql.connector.connect(
    host="zephyr.proxy.rlwy.net",
    port=45048,
    user="root",
    password="uIuVvrvvZeCJdxMQRQXEZIpxWhazphZV",
    database="railway",
)
cursor = connection.cursor()
sql = "DELETE FROM artists WHERE artist_id = %s"
cursor.execute(sql, (artist_id,))
if cursor.rowcount > 0:
    recycle_sql = "INSERT INTO available_artist_ids (artist_id) VALUES (%s)"
    cursor.execute(recycle_sql, (artist_id,))
    connection.commit()
    print(f"Artist with ID '{artist_id}' deleted successfully!")
    print(f"ID '{artist_id}' is now available for reuse.")
else:
    connection.rollback()
    print(f"No artist found with ID '{artist_id}'.")
cursor.execute("SELECT * FROM available_artist_ids")
print("Available IDs:", cursor.fetchall())

cursor.close()
connection.close()
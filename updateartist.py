from database import connect_db
artist_id = input("Enter the artist's ID: ")
genre = input("Enter music genre: ")

connection = connect_db()
if connection is None:
    print("Unable to connect to database.")
    exit()
cursor = connection.cursor()
sql = "UPDATE artists SET genre = %s WHERE artist_id = %s"
cursor.execute(sql, (genre, artist_id))
connection.commit()
if cursor.rowcount > 0:
    print(f"Artist with ID '{artist_id}' updated successfully!")    
else:
    print(f"No artist found with ID '{artist_id}'.")
cursor.close()
connection.close()
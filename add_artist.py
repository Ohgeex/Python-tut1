from database import connect_db
artist_name = input("Enter the artist's name: ")
genre = input("Enter music genre: ")

connection = connect_db()
if connection is None:
    print("Unable to connect to database.")
    exit()
cursor = connection.cursor()
connection.start_transaction()
# Check for available artist IDs
cursor.execute("SELECT artist_id FROM available_artist_ids ORDER BY artist_id LIMIT 1 FOR UPDATE")
result = cursor.fetchone()
if result:
    artist_id = result[0]
    # Remove the ID from available_artist_ids
    cursor.execute("DELETE FROM available_artist_ids WHERE artist_id = %s", (artist_id,))
    cursor.execute("INSERT INTO artists (artist_id, artist_name, genre) VALUES (%s, %s, %s)", (artist_id, artist_name, genre))
else:
    cursor.execute("INSERT INTO artists (artist_name, genre) VALUES (%s, %s)", (artist_name, genre))
    artist_id = cursor.lastrowid

connection.commit()
print(f"Artist '{artist_name}' added successfully with ID '{artist_id}'!")

cursor.close()
connection.close()
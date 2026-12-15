from database import connect_db

connection = connect_db()
if connection is None:
    print("Unable to connect to database.")
    exit()
cursor = connection.cursor(dictionary=True)
try:
    cursor.execute("SELECT * FROM artists")
    artists = cursor.fetchall()
    if artists:
        print("\n========== REGISTERED ARTISTS ==========")
        for artist in artists:
            print(f"Artist ID: {artist['artist_id']}")
            print(f"Artist Name: {artist['artist_name']}")
            print(f"Genre: {artist['genre']}")
            print("_____________________________________")

    else:
        print("No artists found.")
except Exception as err:
    print(f"Error retrieving artists: {err}")
finally:         
    cursor.close()
    connection.close()
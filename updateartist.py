from database import connect_db
from formatting import format_text, format_genre
def update_artist(artist_id, artist_name, genre):
    artist_name = format_text(artist_name)
    genre = format_genre(genre)

    # Validate input
    if not artist_id or not artist_name or not genre:
        return "Please provide Artist ID, Name, and Genre."
    connection = connect_db()
    if connection is None:
        return "Unable to connect to database."
    cursor = connection.cursor()
    try:
        sql = """
        UPDATE artists
        SET artist_name = %s, genre = %s
        WHERE artist_id = %s
        """
        cursor.execute(sql, (artist_name, genre, artist_id))
        if cursor.rowcount > 0:
            connection.commit()
            return( f"Artist '{artist_name}' " "updated successfully!")
        else:
            connection.rollback()
            return f"No artist found with ID '{artist_id}'."
    except Exception as e:
        connection.rollback()
        return f"Error updating artist: {e}"
    finally:
        cursor.close()
        connection.close()

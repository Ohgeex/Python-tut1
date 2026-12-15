from database import connect_db
from formatting import format_text, format_genre
def add_artist(artist_name, genre):

    # Validate input
    artist_name = format_text(artist_name)
    genre = format_genre(genre)
    if not artist_name or not genre:
        return "Please enter both artist name and genre."

    connection = connect_db()

    if connection is None:
        return "Unable to connect to database."

    cursor = connection.cursor()
    try:

        connection.start_transaction()
        # Check for available artist IDs
        cursor.execute(
            "SELECT artist_id FROM available_artist_ids "
            "ORDER BY artist_id LIMIT 1 FOR UPDATE"
        )

        result = cursor.fetchone()

        if result:

            artist_id = result[0]

            # Remove ID from available_artist_ids
            cursor.execute(
                "DELETE FROM available_artist_ids WHERE artist_id = %s",
                (artist_id,)
            )

            cursor.execute(
                "INSERT INTO artists (artist_id, artist_name, genre) "
                "VALUES (%s, %s, %s)",
                (artist_id, artist_name, genre)
            )

        else:

            cursor.execute(
                "INSERT INTO artists (artist_name, genre) "
                "VALUES (%s, %s)",
                (artist_name, genre)
            )

            artist_id = cursor.lastrowid

        connection.commit()

        return (
            f"Artist '{artist_name}' added successfully "
            f"with ID '{artist_id}'!"
        )

    except Exception as e:

        connection.rollback()

        return f"Error adding artist: {e}"

    finally:

        cursor.close()
        connection.close()
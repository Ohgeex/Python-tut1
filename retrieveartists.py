from database import connect_db
def retrieve_artists():
    connection = connect_db()
    if connection is None:
        raise ConnectionError("Unable to connect to database.")
    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artists")
        artists = cursor.fetchall()
        return artists
    except Exception as err:
        raise RuntimeError(f"Error retrieving artists: {err}") from err
    finally:
        if cursor:
            cursor.close()
        connection.close()
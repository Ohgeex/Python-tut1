from database import connect_db
def delete_artist(artist_id):

    # Validate Artist ID
    try:
        artist_id = int(artist_id)
    except (ValueError, TypeError):
        return "Please enter a valid Artist ID."
    connection = connect_db()
    if connection is None:
        return "Unable to connect to database."
    cursor = connection.cursor()
    try:
        connection.start_transaction()
        # Delete artist
        sql = "DELETE FROM artists WHERE artist_id = %s"
        cursor.execute(sql, (artist_id,))
        if cursor.rowcount > 0:
            # Make deleted ID available for reuse
            recycle_sql = """
            INSERT INTO available_artist_ids (artist_id)
            VALUES (%s)
            """
            cursor.execute(recycle_sql, (artist_id,))
            connection.commit()
            return (
                f"Artist with ID '{artist_id}' deleted successfully. "
                f"ID '{artist_id}' is now available for reuse."
            )
        else:
            connection.rollback()
            return f"No artist found with ID '{artist_id}'."
    except Exception as e:
        connection.rollback()
        return f"Error deleting artist: {e}"
    finally:
        cursor.close()
        connection.close() 
from database import connect_db

def delete_artist(artist_id):
    connection = connect_db()
    cursor = connection.cursor()
    try:
        artist_id=int(artist_id)
        sql= "DELETE FROM artists WHERE artist_id =%s"
        cursor.execute(sql, (artist_id,))
        if cursor.rowcount>0:
            recycle_sql="""INSERT INTO available_artist_ids (artist_id) VALUES (%s)"""

            cursor.execute(recycle_sql,(artist_id,))
            connection.commit()
            return(f"Artist with ID '{artist_id}' deleted successfully!" 
                   f"ID'{artist_id}' is now available for reuse .")
        else:
            connection.rollback()
            return f"No artist found with ID '{artist_id}'."
    except Exception as e:
        connection.rollback()
        return f"Error deleting artist: {e}"
    finally:
        cursor.close()
        connection.close()
        
        
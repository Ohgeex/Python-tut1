from database import connect_db
db = connect_db()
if db:
    print("Connection test Succeeded!")
    db.close()
    print("Database connection closed.")
else:
    print("Connection test failed!")
    
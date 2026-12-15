import mysql.connector
import os
from dotenv import load_dotenv
# Load environment variables
load_dotenv()
# Database connection function
def connect_db():
    try:
        db = mysql.connector.connect(
            host=os.getenv("DB_HOST"),user=os.getenv("DB_USER"),password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),port=int(os.getenv("DB_PORT"))
        )
        
        return db
    except mysql.connector.Error as err:
        print(f"Database connection failed: {err}")
        return None
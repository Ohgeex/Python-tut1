from database import connect_db
def main():
    db = connect_db()
    if db:
        print("Ohgee Sounds's Database is ready!")
        db.close()
    if __name__=="__main__":
        main()
        
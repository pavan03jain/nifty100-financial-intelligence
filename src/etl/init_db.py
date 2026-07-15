import sqlite3
import os
from dotenv import load_dotenv

def initialize_database():
    # Load paths from our .env file
    load_dotenv()
    db_path = os.getenv("DB_PATH", "db/nifty100.db")
    
    print(f"Initializing database at: {db_path}...")

    # Read the SQL schema
    with open("db/schema.sql", "r") as f:
        schema = f.read()

    # Connect to SQLite (this automatically creates the file if it doesn't exist)
    conn = sqlite3.connect(db_path)
    
    # Execute the schema and close
    conn.executescript(schema)
    conn.close()
    
    print("Success: All 10 tables have been created.")

if __name__ == "__main__":
    initialize_database()
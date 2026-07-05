import sqlite3

def create_database():
    """It creates the database and table if they don't exists."""
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT,
            marks INTEGER
        )               
    """)

    conn.commit()
    conn.close()
    
if __name__ == "__main__":
    create_database()
import sqlite3


###old sqlite3 database no longer in use

def creating():
  try:
    conn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()
    # Create the students table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Users (
        name TEXT,
        ID TEXT PRIMARY KEY UNIQUE,
        surname TEXT,
        username TEXT,
        password TEXT,
        age TEXT,
    )
    """)
    conn.commit()
    conn.close()
    print("success creating files")
  except:
    print("error error")


def deleting():
  conn = sqlite3.connect('mydatabase.db')
  cursor = conn.cursor()
  cursor.execute("DROP TABLE IF EXISTS Users")
  
if __name__ == "__main__":
  creating()
import os

import psycopg2

from dotenv import load_dotenv

load_dotenv()


def create():
    try:
        conn = psycopg2.connect(host="localhost",dbname="Finance",user="postgres",password=os.getenv("db_pass"))
        cur = conn.cursor()
        try:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    name VARCHAR(255),
                    surname VARCHAR(255),
                    username VARCHAR(255) UNIQUE,
                    password_hash VARCHAR(255),
                    age VARCHAR(3)
                )
                """)

            conn.commit()
        except psycopg2.Error as e:
                print(e)

        cur.close()
        conn.close()
    except psycopg2.Error as e:
        print(e)


def delete():
    try:
        conn = psycopg2.connect(host="localhost",dbname="Finance",user="postgres",password=os.getenv("db_pass"))
        cur = conn.cursor()
        try:
            cur.execute("""DROP TABLE IF EXISTS users""")
            conn.commit()
        except psycopg2.Error as e:
            print(e)
            
        cur.close()
        conn.close()
    except psycopg2.Error as e:
        print(e)
if __name__ =="__main__":
    # connects to my loca postgre
    ## creates the table of users
    delete()
    create()
   
   
   


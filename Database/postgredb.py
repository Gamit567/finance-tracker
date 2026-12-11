import os

import psycopg2

from dotenv import load_dotenv

load_dotenv()


def create():
    ## function to create the table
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
    # function to delete table, if table changes need to be made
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


def sign_up(name,surname,age,username,password):
    # entering the signup information into the database
    try:
        conn = psycopg2.connect(host="localhost",dbname="Finance",user="postgres",password=os.getenv("db_pass"))
        cur = conn.cursor()
        try:
            cur.execute("""INSERT INTO users (name, surname, username, password_hash, age) VALUES (%s, %s, %s, %s, %s)""",
                (name, surname, username, password, int(age)),
            )
            conn.commit()
            print("SUCCESSFULLY CREATED ACCOUNT")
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
   
   
   


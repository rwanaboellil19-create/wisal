import sqlite3

connection = sqlite3.connect("wisal.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users(

id INTEGER PRIMARY KEY AUTOINCREMENT,

name TEXT NOT NULL,

email TEXT UNIQUE NOT NULL,

password TEXT NOT NULL,

gender TEXT,

age INTEGER

)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS activities(

id INTEGER PRIMARY KEY AUTOINCREMENT,

username TEXT NOT NULL,

activity TEXT NOT NULL,

points INTEGER DEFAULT 0

)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS parents(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    father_name TEXT,
    father_status TEXT,
    mother_name TEXT,
    mother_status TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS relatives(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    name TEXT NOT NULL,
    relation TEXT NOT NULL,
    last_visit DATE
)
""")

connection.commit()
connection.close()

print("Database Created Successfully")
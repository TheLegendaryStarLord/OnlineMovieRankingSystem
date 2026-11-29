import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    database=os.getenv("DB_NAME", "movie_ranker"),
)

cur = conn.cursor()
cur.execute("SELECT DATABASE(), VERSION()")
print(cur.fetchone())
cur.execute("SHOW TABLES")
print(cur.fetchall())
conn.close()
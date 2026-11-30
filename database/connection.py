"""Shared MySQL connection helper. Every DAO calls get_connection()."""
import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()  # finds the .env file in the project root


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "movie_ranker"),
        use_pure=True,
    )
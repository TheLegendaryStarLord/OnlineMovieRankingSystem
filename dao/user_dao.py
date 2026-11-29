"""User DAO: all SQL for the Users table (raw SQL, no ORM)."""
from database.connection import get_connection


# CREATE
def create_user(username, email, password_hash):
    """Insert a new user and return the new UserID.
    Raises mysql.connector.IntegrityError if the username or email is taken."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Users (Username, Email, PasswordHash) VALUES (%s, %s, %s)",
            (username, email, password_hash),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


# READ
def get_user_by_email(email):
    """Used for login. Includes PasswordHash, so never send this dict to a page."""
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True, buffered=True)
        cur.execute(
            "SELECT UserID, Username, Email, PasswordHash, TimeCreated, ProfileIMG "
            "FROM Users WHERE Email = %s",
            (email,),
        )
        return cur.fetchone()
    finally:
        conn.close()


def get_user_by_id(user_id):
    """Safe to show on a profile page (no password hash)."""
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True, buffered=True)
        cur.execute(
            "SELECT UserID, Username, Email, TimeCreated, ProfileIMG "
            "FROM Users WHERE UserID = %s",
            (user_id,),
        )
        return cur.fetchone()
    finally:
        conn.close()


# UPDATE
def update_user(user_id, username, email, profile_img):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "UPDATE Users SET Username = %s, Email = %s, ProfileIMG = %s "
            "WHERE UserID = %s",
            (username, email, profile_img, user_id),
        )
        conn.commit()
        return True
    finally:
        conn.close()


def update_password(user_id, new_password_hash):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "UPDATE Users SET PasswordHash = %s WHERE UserID = %s",
            (new_password_hash, user_id),
        )
        conn.commit()
        return True
    finally:
        conn.close()


# DELETE (reviews and watchlist rows go with the user via ON DELETE CASCADE)
def delete_user(user_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM Users WHERE UserID = %s", (user_id,))
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()
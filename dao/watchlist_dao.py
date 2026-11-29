"""Watchlist DAO: all SQL for the UserWatchList table."""
from database.connection import get_connection


# CREATE
def add_to_watchlist(user_id, movie_id):
    """Adding a movie that is already on the list is a harmless no-op.
    Raises mysql.connector.IntegrityError if the user or movie does not exist."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO UserWatchList (UserID, MovieID) VALUES (%s, %s) "
            "ON DUPLICATE KEY UPDATE UserID = UserID",
            (user_id, movie_id),
        )
        conn.commit()
        return True
    finally:
        conn.close()


# READ
def get_watchlist(user_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT m.MovieID, m.Name, m.PosterIMG, m.ReleaseDate, m.AvgReview, "
            "       w.DateAdded "
            "FROM UserWatchList w JOIN Movies m ON w.MovieID = m.MovieID "
            "WHERE w.UserID = %s ORDER BY w.DateAdded DESC",
            (user_id,),
        )
        return cur.fetchall()
    finally:
        conn.close()


def is_in_watchlist(user_id, movie_id):
    conn = get_connection()
    try:
        cur = conn.cursor(buffered=True)
        cur.execute(
            "SELECT 1 FROM UserWatchList WHERE UserID = %s AND MovieID = %s",
            (user_id, movie_id),
        )
        return cur.fetchone() is not None
    finally:
        conn.close()


# DELETE
def remove_from_watchlist(user_id, movie_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM UserWatchList WHERE UserID = %s AND MovieID = %s",
            (user_id, movie_id),
        )
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()
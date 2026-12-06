"""Movie DAO: all SQL for the Movies table.

Users never edit movie info. The only column that changes after a movie is
saved is AvgReview, and review_dao keeps that in sync.
"""
from database.connection import get_connection


# CREATE
def add_movie(movie_id, name, description, mature_rating, release_date,
              language, poster_img):
    """Save a movie (usually fetched from TMDB). Updates description and poster if it already exists."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Movies "
            "(MovieID, Name, Description, MatureRating, ReleaseDate, Language, PosterIMG) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s) "
            "ON DUPLICATE KEY UPDATE MovieID = MovieID, Description = VALUES(Description), PosterIMG = VALUES(PosterIMG)",
            (movie_id, name, description, mature_rating, release_date,
             language, poster_img),
        )
        conn.commit()
        return True
    finally:
        conn.close()

# IMPORT FROM TMDB
def save_tmdb_movie(movie):
    connection = get_connection()
    cursor = connection.cursor()

    poster_path = movie.get("poster_path")

    if poster_path:
        poster_image = f"https://image.tmdb.org/t/p/w500{poster_path}"
    else:
        poster_image = "/static/images/no_poster.png"

    sql = """
        INSERT INTO Movies
        (
            MovieID,
            Name,
            Description,
            MatureRating,
            ReleaseDate,
            Language,
            PosterIMG
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            Name = VALUES(Name),
            Description = VALUES(Description),
            ReleaseDate = VALUES(ReleaseDate),
            Language = VALUES(Language),
            PosterIMG = VALUES(PosterIMG)
    """

    values = (
        movie["id"],
        movie["title"],
        movie.get("overview") or "No description available.",
        "NR",
        movie.get("release_date") or None,
        movie.get("original_language") or None,
        poster_image
    )

    cursor.execute(sql, values)
    connection.commit()

    cursor.close()
    connection.close()

# READ
def get_movie(movie_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True, buffered=True)
        cur.execute("SELECT * FROM Movies WHERE MovieID = %s", (movie_id,))
        return cur.fetchone()
    finally:
        conn.close()


def search_movies(term, limit=20):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT * FROM Movies WHERE Name LIKE %s ORDER BY Name LIMIT %s",
            (f"%{term}%", limit),
        )
        return cur.fetchall()
    finally:
        conn.close()


def get_all_movies(limit=50, offset=0):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT * FROM Movies ORDER BY ReleaseDate DESC LIMIT %s OFFSET %s",
            (limit, offset),
        )
        return cur.fetchall()
    finally:
        conn.close()


def get_top_rated(limit=10):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT * FROM Movies WHERE AvgReview > 0 "
            "ORDER BY AvgReview DESC, Name LIMIT %s",
            (limit,),
        )
        return cur.fetchall()
    finally:
        conn.close()


# DELETE (admin/cleanup only; not exposed to users)
def delete_movie(movie_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM Movies WHERE MovieID = %s", (movie_id,))
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()
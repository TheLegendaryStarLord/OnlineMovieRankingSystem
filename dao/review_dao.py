"""Review DAO: all SQL for the UserReviews table.

Update and delete include "AND UserID = %s" so only the author can change a review.
Every change also recalculates Movies.AvgReview.
"""
from database.connection import get_connection


def _refresh_avg(cur, movie_id):
    cur.execute(
        "UPDATE Movies SET AvgReview = "
        "COALESCE((SELECT AVG(StarRating) FROM UserReviews WHERE MovieID = %s), 0) "
        "WHERE MovieID = %s",
        (movie_id, movie_id),
    )


# CREATE
def create_review(user_id, movie_id, content, star_rating):
    """Returns the new ReviewID.
    Raises mysql.connector.IntegrityError if the user already reviewed this movie
    or the movie/user does not exist."""
    conn = get_connection()
    try:
        cur = conn.cursor(buffered=True)
        cur.execute(
            "INSERT INTO UserReviews (UserID, MovieID, Content, StarRating) "
            "VALUES (%s, %s, %s, %s)",
            (user_id, movie_id, content, star_rating),
        )
        review_id = cur.lastrowid
        _refresh_avg(cur, movie_id)
        conn.commit()
        return review_id
    finally:
        conn.close()


# READ
def get_review(review_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True, buffered=True)
        cur.execute("SELECT * FROM UserReviews WHERE ReviewID = %s", (review_id,))
        return cur.fetchone()
    finally:
        conn.close()


def get_reviews_for_movie(movie_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT r.ReviewID, r.UserID, u.Username, r.Content, r.StarRating, "
            "       r.PublishedDate, r.UpdateDate "
            "FROM UserReviews r JOIN Users u ON r.UserID = u.UserID "
            "WHERE r.MovieID = %s ORDER BY r.PublishedDate DESC",
            (movie_id,),
        )
        return cur.fetchall()
    finally:
        conn.close()


def get_reviews_by_user(user_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT r.ReviewID, r.MovieID, m.Name, m.PosterIMG, r.Content, "
            "       r.StarRating, r.PublishedDate, r.UpdateDate "
            "FROM UserReviews r JOIN Movies m ON r.MovieID = m.MovieID "
            "WHERE r.UserID = %s ORDER BY r.PublishedDate DESC",
            (user_id,),
        )
        return cur.fetchall()
    finally:
        conn.close()


# UPDATE (author only)
def update_review(review_id, user_id, content, star_rating):
    """Returns True if the review exists and belongs to user_id, else False."""
    conn = get_connection()
    try:
        cur = conn.cursor(buffered=True)
        cur.execute(
            "SELECT MovieID FROM UserReviews WHERE ReviewID = %s AND UserID = %s",
            (review_id, user_id),
        )
        row = cur.fetchone()
        if row is None:
            return False
        cur.execute(
            "UPDATE UserReviews SET Content = %s, StarRating = %s, "
            "UpdateDate = CURRENT_TIMESTAMP "
            "WHERE ReviewID = %s AND UserID = %s",
            (content, star_rating, review_id, user_id),
        )
        _refresh_avg(cur, row[0])
        conn.commit()
        return True
    finally:
        conn.close()


# DELETE (author only)
def delete_review(review_id, user_id):
    """Returns True if the review existed and belonged to user_id, else False."""
    conn = get_connection()
    try:
        cur = conn.cursor(buffered=True)
        cur.execute(
            "SELECT MovieID FROM UserReviews WHERE ReviewID = %s AND UserID = %s",
            (review_id, user_id),
        )
        row = cur.fetchone()
        if row is None:
            return False
        cur.execute(
            "DELETE FROM UserReviews WHERE ReviewID = %s AND UserID = %s",
            (review_id, user_id),
        )
        _refresh_avg(cur, row[0])
        conn.commit()
        return True
    finally:
        conn.close()
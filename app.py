import os
import requests
from functools import wraps

from dotenv import load_dotenv
from flask import (Flask, flash, jsonify, redirect, render_template, request,
                   session, url_for)
from mysql.connector import IntegrityError

from dao import movie_dao, review_dao, user_dao, watchlist_dao
from services import auth_service
from services import tmdb_client

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-only-change-me")

MAX_REVIEW_LENGTH = 2000
SEARCH_LIMIT = 50


# ---------- helpers ----------
def find_movies(term):
    term = (term or "").strip()

    if not term:
        return []

    return tmdb_client.search_movies(term)[:SEARCH_LIMIT]

def ensure_movie(movie_id):
    """Return the movie row, fetching it from TMDB and saving it first if we
    have never seen it. Returns None if TMDB doesn't know the id."""
    movie = movie_dao.get_movie(movie_id)
    if movie is not None:
        return movie
    try:
        movie_dao.save_tmdb_movie(tmdb_client.get_movie(movie_id))
    except requests.RequestException:
        return None
    return movie_dao.get_movie(movie_id)


def find_movies_for_watchlist(term):
    """Watchlist search: TMDB results reshaped to match our Movies table, so
    watchlist.html can read MovieID, Name, AvgReview and ReleaseDate."""
    term = (term or "").strip()
    if not term:
        return []
    try:
        found = tmdb_client.search_movies(term)[:SEARCH_LIMIT]
    except requests.RequestException:
        flash("Could not reach TMDB. Please try again.")
        return []

    rows = []
    for m in found:
        saved = movie_dao.get_movie(m["id"])
        rows.append({
            "MovieID": m["id"],
            "Name": m.get("title") or "Untitled",
            "ReleaseDate": m.get("release_date") or "Unknown",
            "AvgReview": saved["AvgReview"] if saved else 0,
        })
    return rows

def login_required(view):
    """For page routes: send signed-out visitors to the sign-in page."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("loggedin"):
            flash("Please sign in first.")
            return redirect(url_for('SignIn'))
        return view(*args, **kwargs)
    return wrapped


def api_login_required(view):
    """For /api routes: answer with JSON instead of redirecting."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("loggedin"):
            return jsonify(error="Please sign in first."), 401
        return view(*args, **kwargs)
    return wrapped


def to_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def start_session(user):
    """The templates read loggedin, Username, Email and ProfileIMG.
    UserID is what the routes use to decide who owns what."""
    session["loggedin"] = True
    session["UserID"] = user["UserID"]
    session["Username"] = user["Username"]
    session["Email"] = user["Email"]
    session["ProfileIMG"] = user["ProfileIMG"]


def safe_next(default):
    """Where to go after a form: the page it came from, if it is one of our own paths."""
    target = request.form.get("next", "")
    if target.startswith("/") and not target.startswith("//"):
        return target
    return default


def parse_review_form():
    """Returns (rating, content), or None if the form is not valid."""
    rating = to_int(request.form.get("star_rating"))
    content = (request.form.get("content") or "").strip()
    if rating is None or not 1 <= rating <= 5:
        return None
    if not content or len(content) > MAX_REVIEW_LENGTH:
        return None
    return rating, content


REVIEW_FORM_ERROR = (f"Please choose 1-5 stars and write a review "
                     f"of up to {MAX_REVIEW_LENGTH} characters.")


# ---------- pages ----------
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/SignUp')
def SignUp():
    return render_template('SignUp.html')


@app.route('/SignIn')
def SignIn():
    return render_template('SignIn.html')


# ---------- accounts ----------
@app.route('/signUp', methods=["GET", "POST"])
def signUp():
    if request.method == "GET":
        return redirect(url_for('SignUp'))
    user_id, message = auth_service.register_user(
        request.form.get("signUpUsername"),
        request.form.get("signUpEmail"),
        request.form.get("signUpPassword"),
        request.form.get("signUpPassword2"),
    )
    if user_id is None:
        flash(message)
        return redirect(url_for('SignUp'))
    flash("Account created. Please sign in.")
    return redirect(url_for('SignIn'))


@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return redirect(url_for('SignIn'))
    user = auth_service.login_user(
        request.form.get("loginEmail"),
        request.form.get("loginPassword"),
    )
    if user is None:
        flash("Invalid email or password.")
        return redirect(url_for('SignIn'))
    start_session(user)
    return redirect(url_for('profile'))


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


@app.route('/Profile')
@login_required
def profile():
    return render_template(
        'Profilepage.html',
        my_reviews=review_dao.get_reviews_by_user(session["UserID"]),
    )


@app.route('/Profile/update', methods=["POST"])
@login_required
def update_profile():
    username = (request.form.get("username") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    if not username or len(username) > 50 or "@" not in email or len(email) > 255:
        flash("Enter a username (up to 50 characters) and a valid email address.")
        return redirect(url_for('profile'))
    try:
        user_dao.update_user(session["UserID"], username, email, session["ProfileIMG"])
    except IntegrityError:
        flash("That username or email is already taken.")
        return redirect(url_for('profile'))
    session["Username"] = username
    session["Email"] = email
    flash("Profile updated.")
    return redirect(url_for('profile'))


# ---------- movies ----------
@app.route('/title', methods=["GET", "POST"])
def title():
    if request.method == "GET":
        return redirect(url_for('home'))
    term = (request.form.get("title") or "").strip()
    return render_template(
        'SearchResults.html',
        searchTitle=find_movies(term),
        query=term,
    )

@app.route('/movies/import', methods=["POST"])
def import_movie():
    movie_id = to_int(request.form.get("tmdb_id"))

    if movie_id is None:
        flash("Invalid movie.")
        return redirect(url_for("home"))

    movie = tmdb_client.get_movie(movie_id)

    movie_dao.save_tmdb_movie(movie)

    return redirect(
        url_for("reviews", MovieID=movie_id)
    )


@app.route('/reviews')
def reviews():
    """The movie page. SearchResults links here as /reviews?MovieID=<id>."""
    movie_id = to_int(request.args.get("MovieID"))
    movie = movie_dao.get_movie(movie_id) if movie_id is not None else None
    if movie is None:
        flash("That movie was not found.")
        return redirect(url_for('home'))

    movie_reviews = review_dao.get_reviews_for_movie(movie_id)
    my_review = None
    on_watchlist = False
    if session.get("loggedin"):
        user_id = session["UserID"]
        my_review = next((r for r in movie_reviews if r["UserID"] == user_id), None)
        on_watchlist = watchlist_dao.is_in_watchlist(user_id, movie_id)
    return render_template(
        'reviews.html',
        movie=movie,
        movie_reviews=movie_reviews,
        my_review=my_review,
        on_watchlist=on_watchlist,
    )


# ---------- reviews (form actions that redirect back to a page) ----------
@app.route('/reviews/add', methods=["POST"])
@login_required
def add_review():
    movie_id = to_int(request.form.get("movie_id"))
    if movie_id is None or movie_dao.get_movie(movie_id) is None:
        flash("That movie was not found.")
        return redirect(url_for('home'))
    back = url_for('reviews', MovieID=movie_id)
    parsed = parse_review_form()
    if parsed is None:
        flash(REVIEW_FORM_ERROR)
        return redirect(back)
    rating, content = parsed
    try:
        review_dao.create_review(session["UserID"], movie_id, content, rating)
    except IntegrityError:
        flash("You have already reviewed this movie. Edit your review instead.")
        return redirect(back)
    flash("Review posted.")
    return redirect(back)


@app.route('/reviews/<int:review_id>/update', methods=["POST"])
@login_required
def edit_review(review_id):
    review = review_dao.get_review(review_id)
    if review is None:
        flash("That review was not found.")
        return redirect(url_for('home'))
    back = url_for('reviews', MovieID=review["MovieID"])
    parsed = parse_review_form()
    if parsed is None:
        flash(REVIEW_FORM_ERROR)
        return redirect(back)
    rating, content = parsed
    # The DAO only updates a row whose UserID matches, so other people's reviews are refused.
    if review_dao.update_review(review_id, session["UserID"], content, rating):
        flash("Review updated.")
    else:
        flash("You can only edit your own reviews.")
    return redirect(back)


@app.route('/reviews/<int:review_id>/delete', methods=["POST"])
@login_required
def remove_review(review_id):
    review = review_dao.get_review(review_id)
    if review is None:
        flash("That review was not found.")
        return redirect(url_for('home'))
    back = safe_next(url_for('reviews', MovieID=review["MovieID"]))
    if review_dao.delete_review(review_id, session["UserID"]):
        flash("Review deleted.")
    else:
        flash("You can only delete your own reviews.")
    return redirect(back)


# ---------- watchlist ----------
@app.route('/watchlist')
@login_required
def watchlist():
    """The watchlist page. It also has a search box (/watchlist?q=...) so movies
    can be found and added without leaving the page."""
    items = watchlist_dao.get_watchlist(session["UserID"])
    query = (request.args.get("q") or "").strip()
    results = find_movies_for_watchlist(query) if query else None
    return render_template(
        'watchlist.html',
        watchlist=items,
        query=query,
        results=results,
        on_list={m["MovieID"] for m in items},
    )


@app.route('/watchlist/add', methods=["POST"])
@login_required
def add_to_watchlist():
    movie_id = to_int(request.form.get("movie_id"))
    if movie_id is None or ensure_movie(movie_id) is None:
        flash("That movie was not found.")
        return redirect(url_for('home'))
    watchlist_dao.add_to_watchlist(session["UserID"], movie_id)
    flash("Added to your watchlist.")
    return redirect(safe_next(url_for('watchlist')))


@app.route('/watchlist/remove', methods=["POST"])
@login_required
def remove_from_watchlist():
    movie_id = to_int(request.form.get("movie_id"))
    if movie_id is None:
        flash("That movie was not found.")
        return redirect(url_for('watchlist'))
    watchlist_dao.remove_from_watchlist(session["UserID"], movie_id)
    flash("Removed from your watchlist.")
    return redirect(safe_next(url_for('watchlist')))


# ---------- JSON API (for testing with curl, or for JavaScript fetch later) ----------
@app.route('/api/movies/<int:movie_id>')
def api_movie_detail(movie_id):
    movie = movie_dao.get_movie(movie_id)
    if movie is None:
        return jsonify(error="Movie not found."), 404
    return jsonify(movie=movie, reviews=review_dao.get_reviews_for_movie(movie_id))


@app.route('/api/reviews', methods=["POST"])
@api_login_required
def api_create_review():
    movie_id = to_int(request.form.get("movie_id"))
    parsed = parse_review_form()
    if movie_id is None or parsed is None:
        return jsonify(error="movie_id, content and a star_rating of 1-5 are required."), 400
    if movie_dao.get_movie(movie_id) is None:
        return jsonify(error="That movie is not in the database yet."), 404
    rating, content = parsed
    try:
        review_id = review_dao.create_review(session["UserID"], movie_id, content, rating)
    except IntegrityError:
        return jsonify(error="You have already reviewed this movie."), 409
    return jsonify(review_id=review_id), 201


@app.route('/api/reviews/<int:review_id>/update', methods=["POST"])
@api_login_required
def api_update_review(review_id):
    parsed = parse_review_form()
    if parsed is None:
        return jsonify(error="content and a star_rating of 1-5 are required."), 400
    rating, content = parsed
    if not review_dao.update_review(review_id, session["UserID"], content, rating):
        return jsonify(error="Review not found, or it is not yours."), 403
    return jsonify(ok=True)


@app.route('/api/reviews/<int:review_id>/delete', methods=["POST"])
@api_login_required
def api_delete_review(review_id):
    if not review_dao.delete_review(review_id, session["UserID"]):
        return jsonify(error="Review not found, or it is not yours."), 403
    return jsonify(ok=True)


@app.route('/api/me/reviews')
@api_login_required
def api_my_reviews():
    return jsonify(review_dao.get_reviews_by_user(session["UserID"]))


@app.route('/api/watchlist')
@api_login_required
def api_get_watchlist():
    return jsonify(watchlist_dao.get_watchlist(session["UserID"]))


@app.route('/api/watchlist/add', methods=["POST"])
@api_login_required
def api_add_to_watchlist():
    movie_id = to_int(request.form.get("movie_id"))
    if movie_id is None:
        return jsonify(error="movie_id is required."), 400
    if movie_dao.get_movie(movie_id) is None:
        return jsonify(error="That movie is not in the database yet."), 404
    watchlist_dao.add_to_watchlist(session["UserID"], movie_id)
    return jsonify(ok=True), 201


@app.route('/api/watchlist/remove', methods=["POST"])
@api_login_required
def api_remove_from_watchlist():
    movie_id = to_int(request.form.get("movie_id"))
    if movie_id is None:
        return jsonify(error="movie_id is required."), 400
    removed = watchlist_dao.remove_from_watchlist(session["UserID"], movie_id)
    return jsonify(ok=removed)


if __name__ == '__main__':
    app.run(debug=True)
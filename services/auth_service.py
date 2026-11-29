"""Auth service: validation and password hashing. The only place passwords are handled."""
from mysql.connector import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

from dao import user_dao

MIN_PASSWORD_LENGTH = 8


def register_user(username, email, password, password2):
    """Returns (user_id, message). user_id is None if registration failed."""
    username = (username or "").strip()
    email = (email or "").strip().lower()
    password = password or ""

    if not username or not email or not password:
        return None, "All fields are required."
    if len(username) > 50:
        return None, "Username must be 50 characters or fewer."
    if "@" not in email or len(email) > 255:
        return None, "Please enter a valid email address."
    if password != password2:
        return None, "Passwords do not match."
    if len(password) < MIN_PASSWORD_LENGTH:
        return None, f"Password must be at least {MIN_PASSWORD_LENGTH} characters."

    try:
        user_id = user_dao.create_user(username, email, generate_password_hash(password))
    except IntegrityError:
        return None, "That username or email is already registered."
    return user_id, "Account created."


def login_user(email, password):
    """Returns the user dict (without the hash) if the credentials are right, else None."""
    user = user_dao.get_user_by_email((email or "").strip().lower())
    if user is None or not check_password_hash(user["PasswordHash"], password or ""):
        return None
    user.pop("PasswordHash")
    return user
"""End-to-end check of every DAO against the real database.
Run from the project root with the venv active:  python test_dao.py
It adds one temporary movie and user, tests everything, then deletes them."""
from dao import movie_dao, review_dao, user_dao, watchlist_dao
from services import auth_service

TEST_MOVIE_ID = 900000001
TEST_EMAIL = "dao_test@example.com"
TEST_PASSWORD = "Passw0rd!x"


def check(label, condition):
    print(("PASS" if condition else "FAIL"), "-", label)
    if not condition:
        raise AssertionError(label)


def cleanup():
    leftover = user_dao.get_user_by_email(TEST_EMAIL)
    if leftover:
        user_dao.delete_user(leftover["UserID"])   # cascades to reviews/watchlist
    movie_dao.delete_movie(TEST_MOVIE_ID)


def main():
    cleanup()  # in case an earlier run was interrupted
    try:
        # movies
        movie_dao.add_movie(TEST_MOVIE_ID, "DAO Test Movie", "Temporary row", "PG",
                            "2020-01-01", "en", "/static/images/no_poster.png")
        check("movie added and readable", movie_dao.get_movie(TEST_MOVIE_ID) is not None)
        check("movie search finds it",
              any(m["MovieID"] == TEST_MOVIE_ID for m in movie_dao.search_movies("DAO Test")))

        # users + login
        user_id, _ = auth_service.register_user("dao_test_user", TEST_EMAIL,
                                                TEST_PASSWORD, TEST_PASSWORD)
        check("user registered", user_id is not None)
        dup_id, _ = auth_service.register_user("dao_test_user", TEST_EMAIL,
                                               TEST_PASSWORD, TEST_PASSWORD)
        check("duplicate registration rejected", dup_id is None)
        check("login with correct password", auth_service.login_user(TEST_EMAIL, TEST_PASSWORD) is not None)
        check("login with wrong password fails", auth_service.login_user(TEST_EMAIL, "wrong") is None)
        user_dao.update_user(user_id, "dao_test_renamed", TEST_EMAIL, "/static/images/default_avatar.png")
        check("user updated", user_dao.get_user_by_id(user_id)["Username"] == "dao_test_renamed")

        # reviews
        review_id = review_dao.create_review(user_id, TEST_MOVIE_ID, "Great", 5)
        check("average is 5.0 after one 5-star review",
              float(movie_dao.get_movie(TEST_MOVIE_ID)["AvgReview"]) == 5.0)
        check("owner can update", review_dao.update_review(review_id, user_id, "Okay", 3))
        check("average follows the update",
              float(movie_dao.get_movie(TEST_MOVIE_ID)["AvgReview"]) == 3.0)
        check("non-owner cannot update", not review_dao.update_review(review_id, user_id + 1, "hack", 1))
        check("non-owner cannot delete", not review_dao.delete_review(review_id, user_id + 1))
        check("reviews listed for movie", len(review_dao.get_reviews_for_movie(TEST_MOVIE_ID)) == 1)
        check("reviews listed for user", len(review_dao.get_reviews_by_user(user_id)) == 1)
        check("owner can delete", review_dao.delete_review(review_id, user_id))
        check("average resets to 0 with no reviews",
              float(movie_dao.get_movie(TEST_MOVIE_ID)["AvgReview"]) == 0.0)

        # watchlist
        watchlist_dao.add_to_watchlist(user_id, TEST_MOVIE_ID)
        watchlist_dao.add_to_watchlist(user_id, TEST_MOVIE_ID)  # duplicate is a no-op
        check("watchlist has one entry", len(watchlist_dao.get_watchlist(user_id)) == 1)
        check("is_in_watchlist", watchlist_dao.is_in_watchlist(user_id, TEST_MOVIE_ID))
        check("remove from watchlist", watchlist_dao.remove_from_watchlist(user_id, TEST_MOVIE_ID))
        check("watchlist empty again", len(watchlist_dao.get_watchlist(user_id)) == 0)

        print("\nAll checks passed.")
    finally:
        cleanup()


if __name__ == "__main__":
    main()

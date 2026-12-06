import os
import requests
from dotenv import load_dotenv

load_dotenv()

TMDB_URL = "https://api.themoviedb.org/3"
TMDB_TOKEN = os.getenv("TMDB_ACCESS_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {TMDB_TOKEN}",
    "accept": "application/json"
}


def search_movies(query):
    response = requests.get(
        f"{TMDB_URL}/search/movie",
        headers=HEADERS,
        params={
            "query": query,
            "language": "en-US",
            "include_adult": False,
            "page": 1
        },
        timeout=10
    )

    response.raise_for_status()
    return response.json()["results"]


def get_movie(movie_id):
    response = requests.get(
        f"{TMDB_URL}/movie/{movie_id}",
        headers=HEADERS,
        params={"language": "en-US"},
        timeout=10
    )

    response.raise_for_status()
    return response.json()
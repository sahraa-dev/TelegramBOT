import requests
import random

BASE_URL = "http://127.0.0.1:8000"


def get_items():

    response = requests.get(f"{BASE_URL}/getItems/")

    if response.status_code != 200:
        return "ERROR"

    return response.json()["item"]


def get_movie_by_name(movie_name):

    movies = get_items()

    if movies == "ERROR":
        return "ERROR"

    for movie in movies:

        if movie[1].lower() == movie_name.lower():

            return (movie[0], movie[1], movie[2])

    return "ERROR"


def get_movie_by_id(movie_id):

    movies = get_items()

    if movies == "ERROR":
        return "ERROR"

    for movie in movies:

        if movie[0] == movie_id:

            return (movie[0], movie[1], movie[2])

    return "ERROR"


def get_random_movie():

    movies = get_items()

    if movies == "ERROR" or len(movies) == 0:
        return "ERROR"

    return random.choice(movies)

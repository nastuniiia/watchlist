import sqlite3
from datetime import date
from watchlist.models import Movie, MovieNotFoundError

SCHEMA = """
CREATE TABLE IF NOT EXISTS movie (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    release_year INTEGER NOT NULL CHECK (release_year > 1880)
);

CREATE TABLE IF NOT EXISTS watch_log (
    id INTEGER PRIMARY KEY,
    movie_id INTEGER NOT NULL REFERENCES movie (id),
    watched_date TEXT NOT NULL,
    rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 10)
);
"""


class WatchlistTracker:
    """Owns a connection to the movie watchlist database."""

    def __init__(self, connection):
        self._connection = connection
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

    def add_movie(self, title, genre, release_year):
        """Insert a new movie and return it with its generated ID."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO movie (title, genre, release_year) VALUES (?, ?, ?)",
                (title, genre, release_year),
            )
        return Movie(cursor.lastrowid, title, genre, release_year)

    def get_movie(self, movie_id):
        """Return the Movie object with this ID, or raise MovieNotFoundError."""
        row = self._connection.execute(
            "SELECT id, title, genre, release_year FROM movie WHERE id = ?",
            (movie_id,),
        ).fetchone()
        if row is None:
            raise MovieNotFoundError(f"There is no movie with id {movie_id}.")
        return Movie(*row)

    def log_watch(self, movie_id, rating, watched_date=None):
        """Record that a movie was watched on a given date with a 1-10 rating."""
        self.get_movie(movie_id)
        watched_date = watched_date or date.today()
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO watch_log (movie_id, watched_date, rating) VALUES (?, ?, ?)",
                (movie_id, watched_date.isoformat(), rating),
            )
        return cursor.lastrowid

    def close(self):
        """Close the database connection."""
        self._connection.close()

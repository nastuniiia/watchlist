from dataclasses import dataclass


class MovieNotFoundError(Exception):
    """Raised when a movie ID does not exist in the database."""


@dataclass
class Movie:
    id: int
    title: str
    genre: str
    release_year: int

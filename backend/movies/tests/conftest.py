import pytest

from movies.domain.models import Movie
from movies.infrastructure.repository import DjangoMovieRepository


def make_movie(
    title: str = "Test Movie",
    tmdb_id: int = 12345,
    year: str = "2020",
    overview: str = "Test overview",
    director: str | None = None,
    poster_url: str | None = None,
    vote_average: float | None = None,
) -> Movie:
    return Movie(
        tmdb_id=tmdb_id,
        title=title,
        year=year,
        overview=overview,
        director=director,
        poster_url=poster_url,
        vote_average=vote_average,
    )


@pytest.fixture
def repository():
    return DjangoMovieRepository()


@pytest.fixture
def setup_movie(repository):
    def _setup(user_id: int, **movie_kwargs) -> Movie:
        movie = make_movie(**movie_kwargs)
        repository.save_all([movie], user_id=user_id)
        return movie
    return _setup

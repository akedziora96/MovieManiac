import pytest

from movies.tests.fakes.fake_email_gateway import FakeEmailGateway
from movies.tests.fakes.fake_movie_repository import FakeMovieRepository
from shared.infrastructure.third_party.tmdb_api.adapter import TmdbV3ApiAdapter


@pytest.fixture
def fake_repo():
    return FakeMovieRepository()


@pytest.fixture
def fake_tmdb_api():
    return TmdbV3ApiAdapter()


@pytest.fixture
def fake_email_gateway():
    return FakeEmailGateway()

import pytest

from movies.models import MovieDB
from movies.tests.conftest import make_movie


@pytest.mark.django_db
def test_repository_save_all_creates_movies(repository, create_user):
    user = create_user()
    movies = [make_movie("Movie One", tmdb_id=3001), make_movie("Movie Two", tmdb_id=3002)]

    repository.save_all(movies, user.id)

    assert MovieDB.objects.count() == 2
    assert user.movies.count() == 2


@pytest.mark.django_db
def test_repository_does_not_duplicate_movies_for_different_users(repository, create_user):
    """Movies should be shared between users, not duplicated"""
    user1 = create_user(email="user1@test.com")
    user2 = create_user(email="user2@test.com")
    movies = [make_movie("Shared Movie", tmdb_id=3003)]

    repository.save_all(movies, user1.id)
    repository.save_all(movies, user2.id)

    assert MovieDB.objects.count() == 1
    assert user1.movies.count() == 1
    assert user2.movies.count() == 1

    assert user1.movies.first().tmdb_id == user2.movies.first().tmdb_id


@pytest.mark.django_db
def test_repository_removes_orphan_movies(repository, create_user):
    """Movie should be deleted when last user removes it from registry"""
    user = create_user()
    movie = make_movie(tmdb_id=3004)
    repository.save_all([movie], user.id)

    movie_db = MovieDB.objects.get(tmdb_id=3004)
    movie_id = movie_db.id
    assert MovieDB.objects.filter(id=movie_id).exists()

    success = repository.remove_from_user_library(movie_id, user.id)

    assert success is True
    assert not MovieDB.objects.filter(id=movie_id).exists()


@pytest.mark.django_db
def test_repository_keeps_movies_with_other_users(repository, create_user):
    """Movie should NOT be deleted if other users still have it"""
    user1 = create_user(email="user1@test.com")
    user2 = create_user(email="user2@test.com")
    movie = make_movie(tmdb_id=3005)

    repository.save_all([movie], user1.id)
    repository.save_all([movie], user2.id)

    movie_db = MovieDB.objects.get(tmdb_id=3005)
    movie_id = movie_db.id
    assert MovieDB.objects.filter(id=movie_id).exists()

    repository.remove_from_user_library(movie_id, user1.id)

    assert MovieDB.objects.filter(id=movie_id).exists()
    db_movie = MovieDB.objects.get(id=movie_id)
    assert db_movie.users.count() == 1
    assert db_movie.users.first().id == user2.id

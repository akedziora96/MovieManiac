import pytest
from datetime import timedelta
from django.utils import timezone

from movies.models import MovieDB, ReviewDB
from movies.infrastructure.queries import get_users_daily_stats


@pytest.fixture
def user_with_movies(create_user, db):
    user = create_user(email="stats@test.com")

    movie1 = MovieDB.objects.create(
        tmdb_id=1001,
        title="Old Movie",
        slug="old-movie",
    )
    movie1.users.add(user)
    movie1.created_at = timezone.now() - timedelta(days=7)
    movie1.save()

    movie2 = MovieDB.objects.create(
        tmdb_id=1002,
        title="New Movie",
        slug="new-movie",
    )
    movie2.users.add(user)
    movie2.liked_by.add(user)

    ReviewDB.objects.create(movie=movie1, user=user, rating=8, text="Great!")
    ReviewDB.objects.create(movie=movie2, user=user, rating=6, text="OK")

    return user


def test_get_users_daily_stats_returns_correct_counts(user_with_movies):
    stats = get_users_daily_stats()

    assert len(stats) == 1
    s = stats[0]
    assert s.user_email == "stats@test.com"
    assert s.total_movies == 2
    assert s.movies_added_today == 1
    assert s.total_reviews == 2
    assert s.liked_movies == 1
    assert s.average_rating == 7.0


def test_get_users_daily_stats_excludes_users_without_movies(create_user, db):
    create_user(email="empty@test.com")

    stats = get_users_daily_stats()

    assert len(stats) == 0


def test_get_users_daily_stats_excludes_inactive_users(create_user, db):
    user = create_user(email="inactive@test.com")
    user.is_active = False
    user.save()

    movie = MovieDB.objects.create(tmdb_id=9999, title="Test", slug="test")
    movie.users.add(user)

    stats = get_users_daily_stats()

    assert len(stats) == 0

from dataclasses import dataclass
from datetime import timedelta
from typing import Optional

from django.db.models import Avg, Count
from django.utils import timezone

from django.contrib.auth import get_user_model
from django.db.models import Q, Subquery, OuterRef

from movies.models import MovieDB, ReviewDB


def get_user_movies(user_id: int):
    return (
        MovieDB.objects.by_user_id(user_id)
        .with_is_liked_by_current_user(user_id)
        .with_average_rating()
        .prefetch_related('reviews__user', 'liked_by')
        .order_by('-created_at')
    )


def get_movie_by_slug(slug: str, user_id: int) -> Optional:
    return (
        MovieDB.objects.by_user_id(user_id)
        .with_is_liked_by_current_user(user_id)
        .with_average_rating()
        .prefetch_related('reviews__user', 'liked_by')
        .filter(slug=slug)
        .first()
    )


def count_user_reviews(user_id: int) -> int:
    return ReviewDB.objects.filter(user_id=user_id).count()


@dataclass
class UserDailyStats:
    user_id: int
    user_email: str
    user_name: str
    total_movies: int
    movies_added_today: int
    total_reviews: int
    reviews_added_today: int
    liked_movies: int
    average_rating: float | None


def get_users_daily_stats() -> list[UserDailyStats]:

    User = get_user_model()
    yesterday = timezone.now() - timedelta(days=1)

    users = (
        User.objects
        .filter(is_active=True)
        .annotate(
            total_movies_count=Count('movies', distinct=True),
            movies_added_today_count=Count('movies', filter=Q(movies__created_at__gte=yesterday), distinct=True),
            total_reviews_count=Count('reviews', distinct=True),
            reviews_added_today_count=Count('reviews', filter=Q(reviews__created_at__gte=yesterday), distinct=True),
            liked_movies_count=Count('liked_movies', distinct=True),
            avg_rating=Avg('reviews__rating'),
        )
        .filter(total_movies_count__gt=0)
        .values(
            'id', 'email', 'first_name',
            'total_movies_count', 'movies_added_today_count',
            'total_reviews_count', 'reviews_added_today_count',
            'liked_movies_count', 'avg_rating',
        )
    )

    return [
        UserDailyStats(
            user_id=u['id'],
            user_email=u['email'],
            user_name=u['first_name'] or u['email'].split("@")[0],
            total_movies=u['total_movies_count'],
            movies_added_today=u['movies_added_today_count'],
            total_reviews=u['total_reviews_count'],
            reviews_added_today=u['reviews_added_today_count'],
            liked_movies=u['liked_movies_count'],
            average_rating=round(u['avg_rating'], 1) if u['avg_rating'] else None,
        )
        for u in users
    ]
from __future__ import annotations

import uuid
from django.db import transaction
from movies.infrastructure.mappers.to_orm import (
    review_to_orm, movie_to_orm_dict,
)
from movies.domain.models import Movie
from movies.infrastructure.mappers.to_domain import movie_db_to_domain
from movies.models import MovieDB, ReviewDB


class DjangoMovieRepository:
    BATCH_SIZE = 200

    def save(self, movie: Movie) -> None:
        with transaction.atomic():
            movie_orm, created = MovieDB.objects.update_or_create(
                id=movie.id,
                defaults=movie_to_orm_dict(movie)
            )
            movie_orm.liked_by.set(movie.likes)
            self._save_new_reviews(movie_orm, movie)

    def save_all(self, movies: list[Movie], user_id: int) -> None:
        if not movies:
            return
        with transaction.atomic():
            movie_map = self._bulk_create_movies(movies)
            self._bulk_link_movies_to_user(movie_map, user_id)

    def get(self, movie_id: uuid.UUID) -> Movie | None:
        try:
            return movie_db_to_domain(
                MovieDB.objects.prefetch_related('reviews').get(pk=movie_id)
            )
        except MovieDB.DoesNotExist:
            return None

    def get_by_slug(self, slug: str) -> Movie | None:
        try:
            return movie_db_to_domain(
                MovieDB.objects.prefetch_related('reviews').get(slug=slug)
            )
        except MovieDB.DoesNotExist:
            return None

    def remove_from_user_library(self, movie_id: uuid.UUID, user_id: int) -> bool:
        try:
            movie = MovieDB.objects.get(pk=movie_id)
            with transaction.atomic():
                movie.users.remove(user_id)
                if movie.users.count() == 0:
                    movie.delete()
            return True
        except MovieDB.DoesNotExist:
            return False

    def remove_from_user_library_by_slug(self, slug: str, user_id: int) -> bool:
        try:
            movie = MovieDB.objects.get(slug=slug)
            with transaction.atomic():
                movie.users.remove(user_id)
                if movie.users.count() == 0:
                    movie.delete()
            return True
        except MovieDB.DoesNotExist:
            return False

    def _bulk_create_movies(self, movies: list[Movie]) -> dict[int, MovieDB]:
        objs = [MovieDB(**movie_to_orm_dict(movie)) for movie in movies]
        MovieDB.objects.bulk_create(objs, batch_size=self.BATCH_SIZE, ignore_conflicts=True)

        tmdb_ids = [movie.tmdb_id for movie in movies]
        saved_movies = MovieDB.objects.filter(tmdb_id__in=tmdb_ids)
        return {m.tmdb_id: m for m in saved_movies}

    def _bulk_link_movies_to_user(self, movie_map: dict[int, MovieDB], user_id: int) -> None:
        ThroughModel = MovieDB.users.through
        relations = [ThroughModel(moviedb_id=m.id, customuser_id=user_id) for m in movie_map.values()]
        ThroughModel.objects.bulk_create(relations, batch_size=self.BATCH_SIZE, ignore_conflicts=True)

    def _save_new_reviews(self, movie_orm: MovieDB, movie: Movie) -> None:
        existing_ids = set(movie_orm.reviews.values_list('id', flat=True))
        new_reviews = [review_to_orm(r, movie_orm) for r in movie.reviews if r.id not in existing_ids]
        if new_reviews:
            ReviewDB.objects.bulk_create(new_reviews, ignore_conflicts=True)

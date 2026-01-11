import copy
import uuid

from movies.domain.models import Movie


class FakeMovieRepository:
    def __init__(self):
        self._movies: dict[uuid.UUID, Movie] = {}
        self._slugs: dict[str, uuid.UUID] = {}
        self._user_movies: dict[int, set[uuid.UUID]] = {}

    def save(self, movie: Movie) -> None:
        self._movies[movie.id] = copy.deepcopy(movie)
        self._slugs[movie.slug] = movie.id

    def save_all(self, movies: list[Movie], user_id: int) -> None:
        if user_id not in self._user_movies:
            self._user_movies[user_id] = set()

        for movie in movies:
            existing = self._find_by_tmdb_id(movie.tmdb_id)
            if existing:
                self._user_movies[user_id].add(existing.id)
            else:
                self.save(movie)
                self._user_movies[user_id].add(movie.id)

    def get(self, movie_id: uuid.UUID) -> Movie | None:
        movie = self._movies.get(movie_id)
        return copy.deepcopy(movie) if movie else None

    def get_by_slug(self, slug: str) -> Movie | None:
        movie_id = self._slugs.get(slug)
        if not movie_id:
            return None
        movie = self._movies.get(movie_id)
        return copy.deepcopy(movie) if movie else None

    def remove_from_user_library(self, movie_id: uuid.UUID, user_id: int) -> bool:
        if user_id not in self._user_movies:
            return False

        if movie_id not in self._user_movies[user_id]:
            return False

        self._user_movies[user_id].discard(movie_id)

        has_users = any(movie_id in movies for movies in self._user_movies.values())
        if not has_users:
            movie = self._movies.pop(movie_id, None)
            if movie:
                self._slugs.pop(movie.slug, None)

        return True

    def remove_from_user_library_by_slug(self, slug: str, user_id: int) -> bool:
        movie_id = self._slugs.get(slug)
        if not movie_id:
            return False
        return self.remove_from_user_library(movie_id, user_id)

    def _find_by_tmdb_id(self, tmdb_id: int) -> Movie | None:
        for movie in self._movies.values():
            if movie.tmdb_id == tmdb_id:
                return movie
        return None

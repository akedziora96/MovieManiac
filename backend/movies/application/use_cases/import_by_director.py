from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

from movies.application.ports import MovieApiClientPort, MovieRepositoryPort
from movies.domain.models import Movie
from shared.dto.tmdb import MovieResult


@dataclass
class ImportResult:
    total_fetched: int
    total_imported: int
    total_skipped: int


class ImportMoviesByDirectorUseCase:
    def __init__(
        self,
        movie_api_client: MovieApiClientPort,
        movie_repository: MovieRepositoryPort
    ):
        self._api = movie_api_client
        self._repo = movie_repository

    def execute(self, director_name: str, user_id: int) -> ImportResult:
        raw_movies: List[MovieResult] = self._api.search_by_director(director_name)

        valid_movies: List[Movie] = []
        for dto in raw_movies:
            movie = self._build_movie(dto)
            if movie:
                valid_movies.append(movie)

        self._repo.save_all(valid_movies, user_id)

        return ImportResult(
            total_fetched=len(raw_movies),
            total_imported=len(valid_movies),
            total_skipped=len(raw_movies) - len(valid_movies)
        )

    def _build_movie(self, dto: MovieResult) -> Optional[Movie]:
        if not dto.title or not dto.tmdb_id:
            return None

        return Movie(
            tmdb_id=dto.tmdb_id,
            title=dto.title,
            year=dto.year or "",
            overview=dto.overview or "",
            poster_url=dto.poster_url,
            vote_average=dto.vote_average,
            director=dto.director,
            runtime=dto.runtime,
            genres=dto.genres or [],
            tagline=dto.tagline or "",
            release_date=self._parse_date(dto.release_date),
            original_language=dto.original_language or "",
            cast=dto.cast or [],
            budget=dto.budget if dto.budget else None,
            revenue=dto.revenue if dto.revenue else None,
        )

    def _parse_date(self, date_str: Optional[str]):
        if not date_str:
            return None
        try:
            return datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            return None

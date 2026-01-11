import logging
from typing import List

from django.conf import settings
from tmdbv3api import Movie as TMDbMovie, Person, TMDb

from shared.domain.exceptions import MovieApiError
from shared.dto import MovieResult

logger = logging.getLogger(__name__)


class TmdbV3ApiAdapter:
    IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"
    MAX_CAST_MEMBERS = 10

    def __init__(self):
        self.tmdb = TMDb()
        self.tmdb.api_key = settings.TMDB_API_KEY
        self.tmdb.language = 'pl-PL'

        self.movie = TMDbMovie()
        self.person = Person()

    def _poster_url(self, poster_path: str | None) -> str | None:
        if not poster_path:
            return None
        return f"{self.IMAGE_BASE_URL}{poster_path}"

    def _get_movie_details(self, tmdb_id: int):
        try:
            return self.movie.details(tmdb_id, append_to_response="credits")
        except Exception as e:
            logger.warning(f"Failed to fetch details for movie {tmdb_id}: {e}")
            return None

    def _extract_cast(self, details) -> List[str]:
        if not details:
            return []
        cast_credits = details.get('credits')
        if not cast_credits:
            return []
        cast = list(cast_credits.cast or [])
        return [member.name for member in cast[:self.MAX_CAST_MEMBERS]]

    def _extract_genres(self, details) -> List[str]:
        if not details:
            return []
        genres = list(details.genres or [])
        return [g.name for g in genres]

    def search_by_director(self, director_name: str) -> List[MovieResult]:
        try:
            search_results = self.person.search(director_name)
            if not search_results.results:
                logger.info(f"No person found for '{director_name}'")
                return []

            director = search_results.results[0]
            logger.info(f"Found person: {director.name} (ID: {director.id})")

            movie_credits = self.person.movie_credits(director.id)

            movies = []
            for item in movie_credits.crew:
                if item.job != 'Director':
                    continue

                details = self._get_movie_details(item.id)
                movie = self._build_movie_result(item, details, director.name)
                movies.append(movie)

            logger.info(f"Found {len(movies)} movies directed by '{director.name}'")
            return movies

        except Exception as e:
            logger.error(f"Error searching director '{director_name}': {e}")
            raise MovieApiError(f"Failed to search by director: {e}") from e

    def _build_movie_result(self, item, details, director_name: str) -> MovieResult:
        if details:
            return MovieResult(
                tmdb_id=item.id,
                title=details.title,
                year=details.release_date[:4] if details.release_date else None,
                poster_url=self._poster_url(details.poster_path),
                overview=details.overview,
                vote_average=details.vote_average,
                director=director_name,
                runtime=details.runtime,
                genres=self._extract_genres(details),
                tagline=details.tagline or "",
                release_date=details.release_date,
                original_language=details.original_language,
                cast=self._extract_cast(details),
                budget=details.budget,
                revenue=details.revenue,
            )
        # Fallback gdy details niedostępne
        return MovieResult(
            tmdb_id=item.id,
            title=item.title,
            year=item.release_date[:4] if item.release_date else None,
            poster_url=self._poster_url(item.poster_path),
            overview=item.overview,
            vote_average=item.vote_average,
            director=director_name,
            runtime=None,
            genres=[],
            tagline="",
            release_date=item.release_date,
            original_language="",
            cast=[],
            budget=None,
            revenue=None,
        )

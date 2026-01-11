from movies.domain.exceptions import MovieNotFoundError
from movies.application.ports import MovieRepositoryPort


class UnlikeMovieUseCase:
    def __init__(self, movie_repository: MovieRepositoryPort):
        self._repo = movie_repository

    def execute(self, slug: str, user_id: int) -> None:
        movie = self._repo.get_by_slug(slug)
        if not movie:
            raise MovieNotFoundError(slug)

        movie.unlike(user_id)
        self._repo.save(movie)
from movies.domain.exceptions import MovieNotFoundError
from movies.application.ports import MovieRepositoryPort


class RemoveFromUserRegistryUseCase:

    def __init__(self, movie_repository: MovieRepositoryPort):
        self._repo = movie_repository

    def execute(self, slug: str, user_id: int) -> None:
        success = self._repo.remove_from_user_library_by_slug(slug, user_id)
        if not success:
            raise MovieNotFoundError(slug)
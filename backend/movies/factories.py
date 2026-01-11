from movies.application.ports import EmailGatewayPort, MovieRepositoryPort
from movies.application.use_cases.add_review import AddReviewUseCase
from movies.application.use_cases.import_by_director import ImportMoviesByDirectorUseCase
from movies.application.use_cases.like import LikeMovieUseCase
from movies.application.use_cases.remove_from_user_registry import RemoveFromUserRegistryUseCase
from movies.application.use_cases.unlike import UnlikeMovieUseCase


def get_movie_repository() -> MovieRepositoryPort:
    from movies.infrastructure.repository import DjangoMovieRepository
    return DjangoMovieRepository()


def get_email_gateway() -> EmailGatewayPort:
    from movies.infrastructure.email_gateway import CeleryEmailGateway
    return CeleryEmailGateway()


def get_like_movie_use_case() -> LikeMovieUseCase:
    return LikeMovieUseCase(movie_repository=get_movie_repository())


def get_unlike_movie_use_case() -> UnlikeMovieUseCase:
    return UnlikeMovieUseCase(movie_repository=get_movie_repository())


def get_add_review_use_case() -> AddReviewUseCase:
    return AddReviewUseCase(
        movie_repository=get_movie_repository(),
        email_gateway=get_email_gateway(),
    )


def get_remove_from_user_registry_use_case() -> RemoveFromUserRegistryUseCase:
    return RemoveFromUserRegistryUseCase(movie_repository=get_movie_repository())


def _get_tmdb_client():
    from shared.infrastructure.third_party.tmdb_api.adapter import TmdbV3ApiAdapter
    return TmdbV3ApiAdapter()


def get_import_movies_by_director_use_case() -> ImportMoviesByDirectorUseCase:
    return ImportMoviesByDirectorUseCase(
        movie_api_client=_get_tmdb_client(),
        movie_repository=get_movie_repository()
    )

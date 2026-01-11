import logging

from drf_spectacular.utils import extend_schema
from rest_framework import mixins, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from movies.api.helpers import not_found, response_error, validate_serializer
from movies.api.serializers import (
    CreateReviewSerializer,
    ImportByDirectorRequestSerializer,
    ImportMoviesResponseSerializer,
    MovieDetailSerializer,
    MovieListSerializer,
)
from movies.domain.exceptions import MovieNotFoundError, ReviewValidationError
from movies.factories import (
    get_add_review_use_case,
    get_import_movies_by_director_use_case,
    get_like_movie_use_case,
    get_remove_from_user_registry_use_case,
    get_unlike_movie_use_case,
)
from movies.infrastructure.queries import count_user_reviews, get_movie_by_slug, get_user_movies
from shared.domain.exceptions import MovieApiError

logger = logging.getLogger(__name__)


class MovieViewSet(
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    permission_classes = [IsAuthenticated]
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'list':
            return MovieListSerializer
        return MovieDetailSerializer

    def get_queryset(self):
        return get_user_movies(self.request.user.id)

    def retrieve(self, request, slug=None, **kwargs):
        movie = get_movie_by_slug(slug, request.user.id)
        if not movie:
            return not_found(f"Movie '{slug}' not found")
        return Response(self.get_serializer(movie).data)

    def destroy(self, request, slug=None, **kwargs):
        try:
            use_case = get_remove_from_user_registry_use_case()
            use_case.execute(slug=slug, user_id=request.user.id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except MovieNotFoundError:
            return not_found(f"Movie '{slug}' not found")

    @action(detail=True, methods=['put'], url_path='like')
    def like(self, request, slug=None):
        try:
            use_case = get_like_movie_use_case()
            use_case.execute(slug=slug, user_id=request.user.id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except MovieNotFoundError:
            return not_found(f"Movie '{slug}' not found")

    @action(detail=True, methods=['delete'], url_path='unlike')
    def unlike(self, request, slug=None):
        try:
            use_case = get_unlike_movie_use_case()
            use_case.execute(slug=slug, user_id=request.user.id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except MovieNotFoundError:
            return not_found(f"Movie '{slug}' not found")

    @action(detail=True, methods=['post'], url_path='reviews')
    def add_review(self, request, slug=None):
        serializer = validate_serializer(CreateReviewSerializer, request.data)
        rating = serializer.validated_data['rating']
        text = serializer.validated_data.get('text', '')
        user_review_count = count_user_reviews(request.user.id)

        try:
            use_case = get_add_review_use_case()
            review_id = use_case.execute(
                slug=slug,
                user_id=request.user.id,
                user_email=request.user.email,
                user_name=request.user.first_name or "Użytkowniku",
                user_review_count=user_review_count,
                rating=rating,
                text=text,
            )
            return Response({'id': str(review_id)}, status=status.HTTP_201_CREATED)
        except MovieNotFoundError:
            return not_found(f"Movie '{slug}' not found")
        except ReviewValidationError as e:
            return response_error(str(e), status_code=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        summary="Import movies by director name (Wikidata + Free Movie DB)",
        request=ImportByDirectorRequestSerializer,
        responses={200: ImportMoviesResponseSerializer},
    )
    @action(detail=False, methods=['post'], url_path='import-by-director')
    def import_by_director(self, request):
        serializer = validate_serializer(ImportByDirectorRequestSerializer, request.data)
        director = serializer.validated_data['director']

        try:
            use_case = get_import_movies_by_director_use_case()
            result = use_case.execute(
                director_name=director, user_id=request.user.id
            )
            return Response({
                'status': 'success',
                'message': f'Imported {result.total_imported} movies by "{director}"',
                'data': {
                    'total_fetched': result.total_fetched,
                    'total_imported': result.total_imported,
                    'total_skipped': result.total_skipped,
                }
            })
        except MovieApiError as e:
            return response_error(
                f"Failed to fetch movies: {str(e)}",
                status_code=status.HTTP_502_BAD_GATEWAY
            )
        except Exception as e:
            logger.exception(f"Unexpected error during director import: {e}")
            return response_error(
                "An unexpected error occurred. Please try again.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
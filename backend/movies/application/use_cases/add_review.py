import uuid

from movies.application.ports import EmailGatewayPort, MovieRepositoryPort
from movies.domain.exceptions import MovieNotFoundError

ACTIVITY_MILESTONE = 3


class AddReviewUseCase:
    def __init__(
        self,
        movie_repository: MovieRepositoryPort,
        email_gateway: EmailGatewayPort,
    ):
        self._repo = movie_repository
        self._email_gateway = email_gateway

    def execute(
        self,
        slug: str,
        user_id: int,
        user_email: str,
        user_name: str,
        user_review_count: int,
        rating: int,
        text: str = "",
    ) -> uuid.UUID:
        movie = self._repo.get_by_slug(slug)
        if not movie:
            raise MovieNotFoundError(slug)

        review = movie.add_review(user_id=user_id, rating=rating, text=text.strip())
        self._repo.save(movie)

        new_review_count = user_review_count + 1
        if new_review_count == ACTIVITY_MILESTONE:
            self._email_gateway.send(
                "activity_thank_you",
                user_email=user_email,
                user_name=user_name,
            )

        return review.id

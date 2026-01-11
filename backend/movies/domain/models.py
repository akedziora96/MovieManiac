import datetime
import uuid
from dataclasses import dataclass, field
from typing import List, Optional, Set

from movies.domain.exceptions import MovieDomainException, ReviewValidationError
from shared.utils import generate_uuid7


@dataclass(frozen=True)
class Review:
    user_id: int
    rating: int
    text: str = ""
    created_at: datetime.datetime = field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc))
    id: uuid.UUID = field(default_factory=generate_uuid7)

    def __post_init__(self):
        if not 1 <= self.rating <= 10:
            raise ReviewValidationError(f"Rating must be between 1 and 10 (got {self.rating})")


@dataclass
class Movie:
    tmdb_id: int
    title: str
    year: str = ""
    overview: str = ""
    poster_url: Optional[str] = None
    vote_average: Optional[float] = None
    director: Optional[str] = None
    runtime: Optional[int] = None
    genres: List[str] = field(default_factory=list)
    tagline: str = ""
    release_date: Optional[datetime.date] = None
    original_language: str = ""
    cast: List[str] = field(default_factory=list)
    budget: Optional[int] = None
    revenue: Optional[int] = None
    id: uuid.UUID = field(default_factory=generate_uuid7)
    slug: str = field(default="")
    _likes: Set[int] = field(default_factory=set, repr=False)
    _reviews: List[Review] = field(default_factory=list, repr=False)

    def __post_init__(self):
        if not self.slug:
            from shared.utils import generate_slug
            object.__setattr__(self, 'slug', generate_slug(self.title, self.id))

    @property
    def likes(self) -> Set[int]:
        return self._likes

    @likes.setter
    def likes(self, value: Set[int]) -> None:
        self._likes = value

    @property
    def reviews(self) -> List[Review]:
        return self._reviews

    @reviews.setter
    def reviews(self, value: List[Review]) -> None:
        self._reviews = value

    def like(self, user_id: int) -> None:
        self._likes.add(user_id)

    def unlike(self, user_id: int) -> None:
        self._likes.discard(user_id)

    def add_review(self, user_id: int, rating: int, text: str = "") -> Review:
        if any(r.user_id == user_id for r in self._reviews):
            raise MovieDomainException(f"User {user_id} already reviewed this movie")
        review = Review(user_id=user_id, rating=rating, text=text)
        self._reviews.append(review)
        return review
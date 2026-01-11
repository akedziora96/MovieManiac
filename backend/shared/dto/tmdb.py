from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class MovieResult:
    tmdb_id: int
    title: str
    imdb_id: Optional[str] = None
    year: Optional[str] = None
    poster_url: Optional[str] = None
    overview: Optional[str] = None
    vote_average: Optional[float] = None
    director: Optional[str] = None
    runtime: Optional[int] = None
    genres: List[str] = field(default_factory=list)
    tagline: str = ""
    release_date: Optional[str] = None
    original_language: str = ""
    cast: List[str] = field(default_factory=list)
    budget: Optional[int] = None
    revenue: Optional[int] = None

from movies.domain.models import Movie, Review
from movies.models import MovieDB


def movie_db_to_domain(movie_db: MovieDB) -> Movie:
    movie = Movie(
        id=movie_db.id,
        tmdb_id=movie_db.tmdb_id,
        title=movie_db.title,
        year=movie_db.year,
        overview=movie_db.overview,
        director=movie_db.director,
        poster_url=movie_db.poster_url,
        vote_average=movie_db.vote_average,
        slug=movie_db.slug,
        runtime=movie_db.runtime,
        genres=movie_db.genres or [],
        tagline=movie_db.tagline or "",
        release_date=movie_db.release_date,
        original_language=movie_db.original_language or "",
        cast=movie_db.cast or [],
        budget=movie_db.budget,
        revenue=movie_db.revenue,
    )
    movie.likes = set(movie_db.liked_by.values_list('id', flat=True))
    movie.reviews = [
        Review(
            id=r.id,
            user_id=r.user_id,
            rating=r.rating,
            text=r.text,
            created_at=r.created_at
        )
        for r in movie_db.reviews.all()
    ]
    return movie

from movies.domain.models import Movie, Review
from movies.models import MovieDB, ReviewDB


def movie_to_orm_dict(movie: Movie) -> dict:
    return {
        'id': movie.id,
        'tmdb_id': movie.tmdb_id,
        'title': movie.title,
        'slug': movie.slug,
        'year': movie.year,
        'overview': movie.overview,
        'director': movie.director,
        'poster_url': movie.poster_url,
        'vote_average': movie.vote_average,
        'runtime': movie.runtime,
        'genres': list(movie.genres),
        'tagline': movie.tagline,
        'release_date': movie.release_date,
        'original_language': movie.original_language,
        'cast': list(movie.cast),
        'budget': movie.budget,
        'revenue': movie.revenue,
    }


def review_to_orm(review: Review, movie_orm: MovieDB) -> ReviewDB:
    return ReviewDB(
        id=review.id,
        movie=movie_orm,
        user_id=review.user_id,
        rating=review.rating,
        text=review.text,
        created_at=review.created_at,
    )

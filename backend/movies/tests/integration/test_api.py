import pytest
from rest_framework import status

from movies.infrastructure.repository import DjangoMovieRepository
from movies.models import MovieDB


@pytest.mark.django_db
def test_movies_list_returns_200_with_pagination(auth_client, setup_movie):
    setup_movie(user_id=auth_client.user.id, title="Movie 1", tmdb_id=1001)
    setup_movie(user_id=auth_client.user.id, title="Movie 2", tmdb_id=1002)

    resp = auth_client.get("/api/movies/")

    assert resp.status_code == status.HTTP_200_OK
    assert len(resp.data['results']) == 2
    assert resp.data['results'][0]['title'] in ["Movie 1", "Movie 2"]
    assert 'likes_count' in resp.data['results'][0]


@pytest.mark.django_db
def test_movies_list_requires_auth(api_client):
    resp = api_client.get("/api/movies/")
    assert resp.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
def test_like_movie_integration(auth_client, setup_movie):
    movie = setup_movie(user_id=auth_client.user.id, title="Test Movie", tmdb_id=2001)

    resp = auth_client.put(f"/api/movies/{movie.slug}/like/")

    assert resp.status_code == status.HTTP_204_NO_CONTENT

    movie_db = MovieDB.objects.get(slug=movie.slug)
    assert auth_client.user in movie_db.liked_by.all()


@pytest.mark.django_db
def test_unlike_movie_integration(auth_client, setup_movie):
    movie = setup_movie(user_id=auth_client.user.id, tmdb_id=2002)
    movie.like(auth_client.user.id)
    repository = DjangoMovieRepository()
    repository.save(movie)

    resp = auth_client.delete(f"/api/movies/{movie.slug}/unlike/")

    assert resp.status_code == status.HTTP_204_NO_CONTENT

    movie_db = MovieDB.objects.get(slug=movie.slug)
    assert auth_client.user not in movie_db.liked_by.all()


@pytest.mark.django_db
def test_add_review_integration(auth_client, setup_movie):
    movie = setup_movie(user_id=auth_client.user.id, tmdb_id=2003)

    resp = auth_client.post(
        f"/api/movies/{movie.slug}/reviews/",
        {"text": "Great movie!", "rating": 8},
        format="json"
    )

    assert resp.status_code == status.HTTP_201_CREATED
    assert "id" in resp.data

    movie_db = MovieDB.objects.get(slug=movie.slug)
    assert movie_db.reviews.count() == 1
    assert movie_db.reviews.first().text == "Great movie!"
    assert movie_db.reviews.first().rating == 8
    assert movie_db.reviews.first().user_id == auth_client.user.id


@pytest.mark.django_db
def test_remove_from_registry_integration(auth_client, setup_movie):
    movie = setup_movie(user_id=auth_client.user.id, tmdb_id=2004)

    resp = auth_client.delete(f"/api/movies/{movie.slug}/")

    assert resp.status_code == status.HTTP_204_NO_CONTENT

    assert not MovieDB.objects.filter(slug=movie.slug).exists()


@pytest.mark.django_db
def test_like_nonexistent_movie_returns_404(auth_client):
    resp = auth_client.put("/api/movies/nonexistent-slug/like/")
    assert resp.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_unlike_nonexistent_movie_returns_404(auth_client):
    resp = auth_client.delete("/api/movies/nonexistent-slug/unlike/")
    assert resp.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_add_review_to_nonexistent_movie_returns_404(auth_client):
    resp = auth_client.post(
        "/api/movies/nonexistent-slug/reviews/",
        {"text": "Review", "rating": 7},
        format="json"
    )
    assert resp.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_remove_nonexistent_movie_returns_404(auth_client):
    resp = auth_client.delete("/api/movies/nonexistent-slug/")
    assert resp.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_add_review_without_rating_returns_400(auth_client, setup_movie):
    movie = setup_movie(user_id=auth_client.user.id, tmdb_id=2005)

    resp = auth_client.post(
        f"/api/movies/{movie.slug}/reviews/",
        {"text": "Good movie"},
        format="json"
    )

    assert resp.status_code == status.HTTP_400_BAD_REQUEST

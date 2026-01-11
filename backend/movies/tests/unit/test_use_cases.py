import pytest

from movies.application.use_cases.add_review import AddReviewUseCase
from movies.application.use_cases.import_by_director import ImportMoviesByDirectorUseCase
from movies.application.use_cases.like import LikeMovieUseCase
from movies.application.use_cases.remove_from_user_registry import RemoveFromUserRegistryUseCase
from movies.application.use_cases.unlike import UnlikeMovieUseCase
from movies.domain.exceptions import MovieNotFoundError
from movies.tests.conftest import make_movie


def test_import_movies_by_director(fake_repo, fake_tmdb_api):
    use_case = ImportMoviesByDirectorUseCase(fake_tmdb_api, fake_repo)

    result = use_case.execute("Test Director", user_id=1)

    assert result.total_fetched >= 0
    assert result.total_imported >= 0


def test_like_movie(fake_repo):
    movie = make_movie()
    fake_repo.save_all([movie], user_id=1)

    slug = movie.slug
    use_case = LikeMovieUseCase(fake_repo)

    use_case.execute(slug, user_id=1)

    saved = fake_repo.get(movie.id)
    assert 1 in saved.likes


def test_unlike_movie(fake_repo):
    movie = make_movie()
    movie.like(1)
    fake_repo.save_all([movie], user_id=1)

    slug = movie.slug
    use_case = UnlikeMovieUseCase(fake_repo)

    use_case.execute(slug, user_id=1)

    saved = fake_repo.get(movie.id)
    assert 1 not in saved.likes


def test_add_review(fake_repo, fake_email_gateway):
    movie = make_movie()
    fake_repo.save_all([movie], user_id=1)
    slug = movie.slug
    use_case = AddReviewUseCase(fake_repo, fake_email_gateway)

    review_id = use_case.execute(
        slug=slug,
        user_id=1,
        user_email="test@example.com",
        user_name="Test",
        user_review_count=0,
        rating=8,
        text="Great movie!",
    )

    saved = fake_repo.get(movie.id)
    assert len(saved.reviews) == 1
    assert saved.reviews[0].id == review_id


def test_add_review_sends_email_on_third_review(fake_repo, fake_email_gateway):
    movie = make_movie()
    fake_repo.save_all([movie], user_id=1)
    slug = movie.slug

    use_case = AddReviewUseCase(fake_repo, fake_email_gateway)

    use_case.execute(
        slug=slug,
        user_id=1,
        user_email="test@example.com",
        user_name="Test",
        user_review_count=2,
        rating=8,
        text="Great movie!",
    )

    assert len(fake_email_gateway.sent) == 1
    assert fake_email_gateway.sent[0]["builder"] == "activity_thank_you"
    assert fake_email_gateway.sent[0]["kwargs"]["user_email"] == "test@example.com"


def test_remove_from_user_registry(fake_repo):
    movie = make_movie()
    fake_repo.save_all([movie], user_id=1)
    slug = movie.slug
    use_case = RemoveFromUserRegistryUseCase(fake_repo)

    use_case.execute(slug, user_id=1)

    saved = fake_repo.get(movie.id)
    assert saved is None


def test_remove_from_user_registry_keeps_movie_with_other_users(fake_repo):
    movie = make_movie()
    fake_repo.save_all([movie], user_id=1)
    fake_repo.save_all([movie], user_id=2)

    slug = movie.slug
    use_case = RemoveFromUserRegistryUseCase(fake_repo)

    use_case.execute(slug, user_id=1)

    saved = fake_repo.get(movie.id)
    assert saved is not None


def test_remove_nonexistent_movie_raises_error(fake_repo):
    use_case = RemoveFromUserRegistryUseCase(fake_repo)

    with pytest.raises(MovieNotFoundError):
        use_case.execute("nonexistent-slug", user_id=1)


def test_like_nonexistent_movie_raises_error(fake_repo):
    use_case = LikeMovieUseCase(fake_repo)

    with pytest.raises(MovieNotFoundError):
        use_case.execute("nonexistent-slug", user_id=1)


def test_unlike_nonexistent_movie_raises_error(fake_repo):
    use_case = UnlikeMovieUseCase(fake_repo)

    with pytest.raises(MovieNotFoundError):
        use_case.execute("nonexistent-slug", user_id=1)


def test_add_review_to_nonexistent_movie_raises_error(fake_repo, fake_email_gateway):
    use_case = AddReviewUseCase(fake_repo, fake_email_gateway)

    with pytest.raises(MovieNotFoundError):
        use_case.execute(
            slug="nonexistent-slug",
            user_id=1,
            user_email="test@example.com",
            user_name="Test",
            user_review_count=0,
            rating=7,
            text="Review",
        )

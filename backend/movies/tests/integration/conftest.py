import pytest
from rest_framework.test import APIClient

from users.models import CustomUser


@pytest.fixture
def create_user(db):
    created_users = []

    def _create_user(email="test@example.com", password="testpass123"):
        user = CustomUser.objects.create_user(
            email=email,
            password=password
        )
        created_users.append(user)
        return user

    yield _create_user

    for user in created_users:
        user.delete()


@pytest.fixture
def user(create_user):
    return create_user()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def auth_client(user, api_client):
    api_client.force_authenticate(user=user)
    api_client.user = user
    return api_client

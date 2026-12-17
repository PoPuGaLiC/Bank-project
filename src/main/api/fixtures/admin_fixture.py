import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.login_user_request import LoginUserRequest


@pytest.fixture
def login_admin_request(api_manager:ApiManager):
    request = LoginUserRequest(username="admin", password="123456")

    return request

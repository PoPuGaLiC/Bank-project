import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest


@pytest.mark.api
class TestLoginUser:

    def test_login_admin(self, api_manager: ApiManager, login_admin_request: LoginUserRequest):
        response = api_manager.admin_steps.login_user(login_admin_request)

        assert login_admin_request.username == response.user.username, 'Имя авторизованного пользователя не совпадает с именем запроса'
        assert response.user.role == "ROLE_ADMIN", 'Роль авторизованного пользователя не совпадает с ролью запроса'

    def test_login_user(self, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.admin_steps.login_user(create_user_request)

        assert create_user_request.username == response.user.username, 'Имя авторизованного пользователя не совпадает с именем запроса'
        assert response.user.role == "ROLE_USER", 'Роль авторизованного пользователя не совпадает с ролью запроса'

    def test_login_credit_user(self, api_manager: ApiManager, create_credit_user_request: CreateCreditUserRequest):
        response = api_manager.admin_steps.login_credit_user(create_credit_user_request)

        assert create_credit_user_request.username == response.user.username, 'Имя авторизованного пользователя не совпадает с именем запроса'
        assert response.user.role == "ROLE_CREDIT_SECRET", 'Роль авторизованного пользователя не совпадает с ролью запроса'

import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.user_crud import UserCrudDb as User


@pytest.mark.api
class TestCreateUser:
    @pytest.mark.parametrize(
        "create_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    def test_create_user_valid(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                               db_session: Session):
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username, 'Имя созданного пользователя не совпадает с именем в запросе'
        assert create_user_request.role == response.role, 'Роль созданного пользователя не совпадает с ролью в запросе'

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)

        assert create_user_request.username == user_from_db.username, 'Созданного пользователя нет в БД'

    @pytest.mark.parametrize(
        "create_credit_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    def test_create_credit_user_valid(self, api_manager: ApiManager,
                                      create_credit_user_request: CreateCreditUserRequest, db_session: Session):
        response = api_manager.admin_steps.create_credit_user(create_credit_user_request)

        assert create_credit_user_request.username == response.username, 'Имя созданного пользователя не совпадает с именем в запросе'
        assert create_credit_user_request.role == response.role, 'Роль созданного пользователя не совпадает с ролью в запросе'

        user_from_db = User.get_user_by_username(db_session, create_credit_user_request.username)

        assert create_credit_user_request.username == user_from_db.username, 'Имя созданного пользователя не совпадает с именем в БД'

    @pytest.mark.parametrize(
        "username,password",
        [
            ("абв", "Pas!sw0rd"),
            ("ab", "Pas!sw0rd"),
            ("ab!d", "Pas!sw0rd"),
            ("InvMax", "Pas!sw0rdж"),
            ("InvMax2", "Pas!s0"),
            ("InvMax3", "pas!sw0rd"),
            ("InvMax4", "PAS!SW0RD"),
            ("InvMax5", "Passw0rd"),
            ("InvMax6", "Pas!sword"),

        ]
    )
    def test_create_user_invalid(self, username: str, password: str, api_manager: ApiManager, db_session: Session):
        request = CreateUserRequest(username=username, password=password, role="ROLE_USER")

        api_manager.admin_steps.create_invalid_user(request)

        user_from_db = User.get_user_by_username(db_session, request.username)

        assert user_from_db is None, 'Пользватель создан, ошибка'

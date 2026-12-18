import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestCreateCredit:
    def test_create_credit(self, api_manager: ApiManager, create_credit_user_request: CreateCreditUserRequest,
                           create_credit_request: CreateCreditRequest, db_session: Session):
        response = api_manager.user_steps.create_credit(create_credit_user_request, create_credit_request)

        assert create_credit_request.amount == response.balance, 'Размер созданного кредита не равен запрашиваемому значению кредита'

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)

        assert credit_from_db.id == response.creditId, 'Кредит не создан, id кредита нет в БД'
        assert credit_from_db.balance is not None, 'Поле баланса для созданного кредита отсутсвует в БД'

    def test_create_invalid_credit(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                                   create_credit_request: CreateCreditRequest, db_session: Session):
        api_manager.user_steps.create_invalid_credit(create_user_request, create_credit_request)

        credit_from_db = Credit.get_credit_by_account_id(db_session, create_credit_request.accountId)

        assert credit_from_db is None, 'Кредит не отсутсвует в БД'

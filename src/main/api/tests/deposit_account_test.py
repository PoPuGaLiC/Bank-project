import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.mark.api
class TestDepositAccount:
    def test_deposit_account(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                             deposit_account_request: DepositAccountRequest, db_session: Session):
        response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

        assert deposit_account_request.accountId == response.id, 'Пополнение аккаунта с неправильным id'
        assert deposit_account_request.amount == response.balance, 'Пополнение аккаунта не совпало с конечным балансом аккаунта'

        account_from_db = Account.get_account_by_id(db_session, response.id)

        assert account_from_db.balance == response.balance, 'Баланс в БД не совпадает с балансом в запросе'

    @pytest.mark.parametrize(
        "amount",
        [
            999.9,
            9001,
        ]
    )
    def test_deposit_invalid_account(self, amount: float, api_manager: ApiManager,
                                     create_user_request: CreateUserRequest,
                                     create_account_response: CreateAccountResponse, db_session: Session):
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)

        api_manager.user_steps.deposit_invalid_account(create_user_request, deposit_account_request)

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)

        assert account_from_db.balance == 0, 'Баланс в БД не должен пополниться'

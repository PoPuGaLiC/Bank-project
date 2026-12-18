import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                              create_account_response: CreateAccountResponse,
                              max_deposit_account_request: DepositAccountRequest,
                              transfer_account_request: TransferAccountRequest,
                              create_credit_account_response: CreateCreditResponse,
                              deposit_account_more_than_transfer_response: DepositAccountResponse,
                              db_session: Session):

        response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)

        assert transfer_account_request.fromAccountId == response.fromAccountId, 'Аккаунт отправки перевода в запросе не совпадает с аккаунтом в ответе'
        assert transfer_account_request.toAccountId == response.toAccountId, 'Аккаунт получения перевода в запросе не совпадает с аккаунтом в ответе'
        assert response.fromAccountIdBalance == deposit_account_more_than_transfer_response.balance - transfer_account_request.amount, 'Текущий баланс аккаунта отправки перевода не совпадает с разностью баланса аккаунта и перевода'

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)
        credit_account_from_db = Account.get_account_by_id(db_session, create_credit_account_response.id)

        assert account_from_db.balance == deposit_account_more_than_transfer_response.balance - transfer_account_request.amount, 'Баланс в БД не совпадает с разностью баланса и перевода'
        assert credit_account_from_db.balance == transfer_account_request.amount, 'Баланс в БД не совпадает с переводом'

    @pytest.mark.parametrize(
        "amount",
        [
            499.9,
            10001,
        ]
    )
    def test_transfer_invalid_account(self, amount: float, api_manager: ApiManager,
                                      create_user_request: CreateUserRequest,
                                      create_account_response: CreateAccountResponse,
                                      create_credit_account_response: CreateCreditResponse,
                                      max_deposit_account_request: DepositAccountRequest,
                                      deposit_account_more_than_transfer_response: DepositAccountResponse,
                                      db_session: Session):
        transfer_invalid_account_request = TransferAccountRequest(
            fromAccountId=create_account_response.id,
            toAccountId=create_credit_account_response.id,
            amount=amount)

        api_manager.user_steps.transfer_invalid_account(create_user_request, transfer_invalid_account_request)

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)
        credit_account_from_db = Account.get_account_by_id(db_session, create_credit_account_response.id)

        assert account_from_db.balance == deposit_account_more_than_transfer_response.balance, 'Баланс в БД не совпадает с балансом до невыполненного перевода'
        assert credit_account_from_db.balance == 0, ('Баланс в БД не равен нулю')

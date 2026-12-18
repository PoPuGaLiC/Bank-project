import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.repay_credit_request import RepayCreditRequest


@pytest.mark.api
class TestRepayCredit:
    def test_repay_credit(self, api_manager: ApiManager,
                          max_deposit_credit_account_request: DepositAccountRequest,
                          create_credit_request: CreateCreditRequest,
                          create_credit_user_request: CreateCreditUserRequest,
                          repay_credit_request: RepayCreditRequest,
                          deposit_credit_account_more_than_credit_response: DepositAccountResponse,
                          db_session: Session):
        response = api_manager.user_steps.repay_credit(create_credit_user_request, repay_credit_request)

        assert repay_credit_request.creditId == response.creditId, 'ID кредита в запросе не совпадает с id кредита в ответе'
        assert repay_credit_request.amount == response.amountDeposited, 'Сумма погашения кредита в запросе не совпадает с значением погашенной сумммы'

        account_from_db = Account.get_account_by_id(db_session, create_credit_request.accountId)
        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)

        assert credit_from_db.balance == 0, 'Кредит не погашен. Баланс в БД не равен нулю'
        assert account_from_db.balance == deposit_credit_account_more_than_credit_response.balance - create_credit_request.amount, 'Остаток баланса в БД не совпал с разностью баланса с кредитом'

    def test_repay_invalid_credit(self, api_manager: ApiManager,
                                  max_deposit_credit_account_request: DepositAccountRequest,
                                  create_credit_request: CreateCreditRequest,
                                  create_credit_user_request: CreateCreditUserRequest,
                                  repay_credit_request: RepayCreditRequest,
                                  deposit_credit_account_more_than_credit_response: DepositAccountResponse,
                                  db_session: Session):
        response = api_manager.user_steps.repay_credit(create_credit_user_request, repay_credit_request)
        api_manager.user_steps.repay_invalid_credit(create_credit_user_request, repay_credit_request)

        account_from_db = Account.get_account_by_id(db_session, create_credit_request.accountId)
        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)

        assert credit_from_db.balance == 0, 'Кредит не погашен. Баланс в БД не равен нулю'
        assert account_from_db.balance == deposit_credit_account_more_than_credit_response.balance - create_credit_request.amount, 'Остаток баланса в БД не совпал с разностью баланса с кредитом'

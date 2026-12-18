import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def create_user_request(api_manager: ApiManager):
    request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(request)

    return request


@pytest.fixture
def create_account_response(api_manager: ApiManager,
                            create_user_request: CreateUserRequest):
    response = api_manager.user_steps.create_account(create_user_request)

    return response


@pytest.fixture
def deposit_account_request(create_account_response: CreateAccountResponse):
    request = RandomModelGenerator.generate(DepositAccountRequest)
    request.accountId = create_account_response.id

    return request


@pytest.fixture
def max_deposit_account_request(create_account_response: CreateAccountResponse):
    request = DepositAccountRequest(
        accountId=create_account_response.id,
        amount=DepositAccountRequest.MAX_SINGLE_DEPOSIT
    )
    return request


@pytest.fixture
def deposit_account_more_than_transfer_response(api_manager: ApiManager, create_user_request: CreateUserRequest, max_deposit_account_request:DepositAccountRequest,transfer_account_request: TransferAccountRequest):
    deposit_account = api_manager.user_steps.deposit_more_than_required_amount(
        create_user_request,
        max_deposit_account_request,
        transfer_account_request.amount
    )
    return deposit_account

@pytest.fixture
def transfer_account_request(api_manager: ApiManager,
                             create_user_request: CreateUserRequest,
                             create_account_response: CreateAccountResponse,
                             create_credit_account_response: CreateCreditResponse):
    transfer_random_request = RandomModelGenerator.generate(TransferAccountRequest)

    request = TransferAccountRequest(
        fromAccountId=create_account_response.id,
        toAccountId=create_credit_account_response.id,
        amount=transfer_random_request.amount
    )
    return request


# CREDIT USER
@pytest.fixture
def create_credit_user_request(api_manager: ApiManager):
    request = RandomModelGenerator.generate(CreateCreditUserRequest)
    api_manager.admin_steps.create_credit_user(request)

    return request


@pytest.fixture
def create_credit_account_response(api_manager: ApiManager,
                                   create_credit_user_request: CreateCreditUserRequest):
    response = api_manager.user_steps.create_account(create_credit_user_request)

    return response


@pytest.fixture
def deposit_credit_account_request(create_credit_account_response: CreateCreditResponse):
    request = RandomModelGenerator.generate(DepositAccountRequest)
    request.accountId = create_credit_account_response.id

    return request


@pytest.fixture
def max_deposit_credit_account_request(create_credit_account_response: CreateCreditResponse):
    request = DepositAccountRequest(accountId=create_credit_account_response.id,
                                    amount=DepositAccountRequest.MAX_SINGLE_DEPOSIT)
    return request


@pytest.fixture
def deposit_credit_account_more_than_credit_response(api_manager: ApiManager, create_credit_user_request: CreateCreditUserRequest, max_deposit_credit_account_request:DepositAccountRequest,create_credit_request: CreateCreditRequest):
    deposit_credit_account = api_manager.user_steps.deposit_more_than_required_amount(
        create_credit_user_request,
        max_deposit_credit_account_request,
        create_credit_request.amount
    )
    return deposit_credit_account

@pytest.fixture
def create_credit_request(create_credit_account_response: CreateCreditResponse):
    request = RandomModelGenerator.generate(CreateCreditRequest)
    request.accountId = create_credit_account_response.id

    return request


@pytest.fixture
def repay_credit_request(api_manager: ApiManager,
                         create_credit_user_request: CreateCreditUserRequest,
                         create_credit_account_response: CreateCreditResponse,
                         create_credit_request: CreateCreditRequest,
                         max_deposit_credit_account_request: DepositAccountRequest):
    create_credit_response = api_manager.user_steps.create_credit(create_credit_user_request, create_credit_request)

    repay_credit_request = RepayCreditRequest(
        creditId=create_credit_response.creditId,
        accountId=create_credit_account_response.id,
        amount=create_credit_request.amount
    )
    return repay_credit_request

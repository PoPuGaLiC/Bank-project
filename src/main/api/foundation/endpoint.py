from dataclasses import dataclass
from enum import Enum
from typing import Type, Optional
from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_credit_user_response import CreateCreditUserResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.login_credit_user_request import LoginCreditUserRequest
from src.main.api.models.login_credit_user_response import LoginCreditUserResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.repay_credit_response import RepayCreditResponse
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.models.transfer_account_response import TransferAccountResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        url="/admin/create",
        request_model=CreateUserRequest,
        response_model=CreateUserResponse
    )
    ADMIN_CREATE_CREDIT_USER = EndpointConfiguration(
        url="/admin/create",
        request_model=CreateCreditUserRequest,
        response_model=CreateCreditUserResponse
    )
    ADMIN_DELETE_USER = EndpointConfiguration(
        url="/admin/users",
        request_model=None,
        response_model=None
    )
    LOGIN_USER = EndpointConfiguration(
        url="/auth/token/login",
        request_model=LoginUserRequest,
        response_model=LoginUserResponse
    )
    LOGIN_CREDIT_USER = EndpointConfiguration(
        url="/auth/token/login",
        request_model=LoginCreditUserRequest,
        response_model=LoginCreditUserResponse
    )
    USER_CREATE_ACCOUNT = EndpointConfiguration(
        url="/account/create",
        request_model=None,
        response_model=CreateAccountResponse
    )
    USER_DEPOSIT_ACCOUNT = EndpointConfiguration(
        url="/account/deposit",
        request_model=DepositAccountRequest,
        response_model=DepositAccountResponse
    )
    USER_CREATE_CREDIT = EndpointConfiguration(
        url="/credit/request",
        request_model=CreateCreditRequest,
        response_model=CreateCreditResponse
    )
    USER_REPAY_CREDIT = EndpointConfiguration(
        url="/credit/repay",
        request_model=RepayCreditRequest,
        response_model=RepayCreditResponse
    )
    USER_TRANSFER_ACCOUNT = EndpointConfiguration(
        url="/account/transfer",
        request_model=TransferAccountRequest,
        response_model=TransferAccountResponse
    )

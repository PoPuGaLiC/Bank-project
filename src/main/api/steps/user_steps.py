import math
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.USER_CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposit_account(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.USER_DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_account_request)

        return response

    def deposit_more_than_required_amount(self, create_user_request: CreateUserRequest,
                                          deposit_account_request: DepositAccountRequest, target_amount: float):
        steps_count = math.ceil(target_amount / deposit_account_request.amount)
        for i in range(steps_count):
            response = ValidateCrudRequester(
                RequestSpecs.auth_headers(
                    username=create_user_request.username,
                    password=create_user_request.password
                ),
                Endpoint.USER_DEPOSIT_ACCOUNT,
                ResponseSpecs.request_ok()
            ).post(deposit_account_request)

        return response

    def deposit_invalid_account(self, create_user_request: CreateUserRequest,
                                deposit_account_request: DepositAccountRequest):
        CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.USER_DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(deposit_account_request)

    def create_credit(self, create_credit_user_request: CreateCreditUserRequest,
                      create_credit_request: CreateCreditRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.USER_CREATE_CREDIT,
            ResponseSpecs.request_created()
        ).post(create_credit_request)
        return response

    def create_invalid_credit(self, create_user_request: CreateUserRequest, create_credit_request: CreateCreditRequest):
        CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.USER_CREATE_CREDIT,
            ResponseSpecs.request_forbidden()
        ).post(create_credit_request)

    def repay_credit(self, create_credit_user_request: CreateCreditUserRequest,
                     create_credit_request: CreateCreditRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.USER_REPAY_CREDIT,
            ResponseSpecs.request_ok()
        ).post(create_credit_request)
        return response

    def repay_invalid_credit(self, create_credit_user_request: CreateCreditUserRequest,
                             create_credit_request: CreateCreditRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.USER_REPAY_CREDIT,
            ResponseSpecs.request_conflict()
        ).post(create_credit_request)
        return response

    def transfer_account(self, create_user_request: CreateUserRequest,
                         transfer_account_request: TransferAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.USER_TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_account_request)
        return response

    def transfer_invalid_account(self, create_user_request: CreateUserRequest,
                                 transfer_account_request: TransferAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.USER_TRANSFER_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(transfer_account_request)
        return response

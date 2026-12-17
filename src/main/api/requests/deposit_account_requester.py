import requests

from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.requests.requester import Requester


class DepositAccountRequester(Requester):
    def post(self, deposit_account_request: DepositAccountRequest) -> DepositAccountResponse | Response:
        url = f"{self.base_url}/account/deposit"
        response = requests.post(
            url=url,
            headers=self.headers,
            json=deposit_account_request.model_dump()
        )
        self.response_spec(response)
        return DepositAccountResponse(**response.json())

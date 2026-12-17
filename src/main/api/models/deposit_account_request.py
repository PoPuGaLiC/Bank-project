from typing import Annotated, ClassVar
from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel


class DepositAccountRequest(BaseModel):
    MAX_SINGLE_DEPOSIT: ClassVar[float] = 9000.0
    accountId: int
    amount: Annotated[float, CreationRule(regex=r"^([1-8]\d{3}|9000)$")]

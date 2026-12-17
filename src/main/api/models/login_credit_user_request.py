from src.main.api.models.base_model import BaseModel


class LoginCreditUserRequest(BaseModel):
    username: str
    password: str

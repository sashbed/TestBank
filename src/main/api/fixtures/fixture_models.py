from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_response import CreditResponse

class UserWithAccountData(BaseModel):
    user: CreateUserRequest
    account_id: int

class UserWithCreditData(BaseModel):
    user: CreateUserRequest
    account_id: int
    credit: CreditResponse

class UserWithTwoAccountsData(BaseModel):
    user: CreateUserRequest
    account1_id: int
    account2_id: int

class UserWithDepositOnFirstAccountData(BaseModel):
    user: CreateUserRequest
    account1_id: int
    account2_id: int
    balance: float

class UserWithCreditOnFirstAccountData(BaseModel):
    user: CreateUserRequest
    account2_id: int


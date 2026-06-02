from typing import Callable

import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse


@pytest.fixture
def create_user_request(api_manager: ApiManager) -> Callable[[str], CreateUserRequest]:
    def create_user(role: str = "ROLE_USER")-> CreateUserRequest:
        user = RandomModelGenerator.generate(CreateUserRequest)
        user.role = role
        api_manager.admin_steps.create_user(user)
        return user

    return create_user


@pytest.fixture
def create_account_request(api_manager: ApiManager) -> Callable[[CreateUserRequest], int]:
    def create(user: CreateUserRequest) -> int:
        account = api_manager.user_steps.create_account(user)
        return account.id

    return create


@pytest.fixture
def user_with_account(create_user_request, create_account_request) -> Callable[[str], tuple[CreateUserRequest, int]]:
    def create(role: str = "ROLE_USER")->  tuple[CreateUserRequest, int]:
        user = create_user_request(role=role)
        account_id = create_account_request(user)
        return user, account_id

    return create

@pytest.fixture
def user_with_credit(api_manager: ApiManager,user_with_account)-> Callable[[float, int], tuple[CreateUserRequest, int, CreditResponse]]:
    def create(amount:float, term_months:int)-> tuple[CreateUserRequest, int, CreditResponse]:
        user, account_id = user_with_account(role="ROLE_CREDIT_SECRET")
        credit_request = CreditRequest(accountId=account_id, amount=amount, termMonths=term_months)
        response = api_manager.user_steps.credit(credit_request, user)
        return user,account_id, response
    return create


from typing import Callable

import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.fixture_models import UserWithAccountData, UserWithCreditData, UserWithTwoAccountsData, \
    UserWithDepositOnFirstAccountData, UserWithCreditOnFirstAccountData
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.deposit_request import DepositRequest


@pytest.fixture
def create_user_request(api_manager: ApiManager) -> Callable[[str], CreateUserRequest]:
    def create_user(role: str = "ROLE_USER") -> CreateUserRequest:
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
def user_with_account(create_user_request, create_account_request) -> Callable[[str], UserWithAccountData]:
    def create(role: str = "ROLE_USER") -> UserWithAccountData:
        user = create_user_request(role=role)
        account_id = create_account_request(user)
        return UserWithAccountData(user=user, account_id=account_id)

    return create


@pytest.fixture
def user_with_two_accounts(create_user_request, create_account_request) -> Callable[[str], UserWithTwoAccountsData]:
    def create(role: str = "ROLE_USER") -> UserWithTwoAccountsData:
        user = create_user_request(role=role)
        account1_id = create_account_request(user)
        account2_id = create_account_request(user)
        return UserWithTwoAccountsData(user=user, account1_id=account1_id, account2_id=account2_id)

    return create


@pytest.fixture
def user_with_deposit_on_first_account(api_manager, user_with_two_accounts)-> Callable[[float,str], UserWithDepositOnFirstAccountData]:
    def create(amount: float, role: str = "ROLE_USER")-> UserWithDepositOnFirstAccountData:
        user_accounts = user_with_two_accounts(role=role)
        deposit_request = DepositRequest(accountId=user_accounts.account1_id, amount=amount)
        deposit_response = api_manager.user_steps.deposit(deposit_request, user_accounts.user)
        return UserWithDepositOnFirstAccountData(user=user_accounts.user, account1_id=user_accounts.account1_id,
                                                 account2_id=user_accounts.account2_id,
                                                 balance=deposit_response.balance)
    return create


@pytest.fixture
def user_with_credit(api_manager: ApiManager, user_with_account) -> Callable[[float, int], UserWithCreditData]:
    def create(amount: float, term_months: int) -> UserWithCreditData:
        user_account = user_with_account(role="ROLE_CREDIT_SECRET")
        credit_request = CreditRequest(accountId=user_account.account_id, amount=amount, termMonths=term_months)
        response = api_manager.user_steps.credit(credit_request, user_account.user)
        return UserWithCreditData(user=user_account.user, account_id=user_account.account_id, credit=response)

    return create

@pytest.fixture
def user_with_credit_on_first_account(api_manager: ApiManager, user_with_two_accounts)->Callable[[float,int], UserWithCreditOnFirstAccountData]:
    def create(amount: float, termMonths: int):
        user_accounts = user_with_two_accounts(role="ROLE_CREDIT_SECRET")
        credit_request = CreditRequest(accountId=user_accounts.account1_id, amount=amount, termMonths=termMonths)
        response = api_manager.user_steps.credit(credit_request, user_accounts.user)
        return UserWithCreditOnFirstAccountData(user=user_accounts.user,account2_id=user_accounts.account2_id)
    return create


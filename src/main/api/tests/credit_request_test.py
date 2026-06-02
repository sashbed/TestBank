from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestCreditRequest:
    def test_credit_request(self, api_manager: ApiManager,
                            user_with_account: Callable[[str], tuple[CreateUserRequest, int]], db_session: Session):
        user, account_id = user_with_account(role="ROLE_CREDIT_SECRET")
        request = CreditRequest(accountId=account_id, amount=5000, termMonths=12)
        response = api_manager.user_steps.credit(request, user)
        assert response.amount == request.amount
        assert response.balance == request.amount
        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId, "Созданного кредита нет в БД"

    def test_one_credit_per_account_request(self, api_manager,
                                            user_with_account: Callable[[str], tuple[CreateUserRequest, int]],
                                            create_account_request: Callable[[CreateUserRequest], int]):
        user, account1_id = user_with_account(role="ROLE_CREDIT_SECRET")
        account2_id = create_account_request(user)

        first_credit_request = CreditRequest(accountId=account1_id, amount=5000, termMonths=12)
        api_manager.user_steps.credit(first_credit_request, user)

        second_credit_request = CreditRequest(accountId=account2_id, amount=5000, termMonths=12)
        api_manager.user_steps.second_credit_per_user(second_credit_request, user)

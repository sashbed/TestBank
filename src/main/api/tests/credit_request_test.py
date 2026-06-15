from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.fixture_models import UserWithAccountData, UserWithCreditOnFirstAccountData
from src.main.api.models.credit_request import CreditRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestCreditRequest:
    def test_credit_request(self, api_manager: ApiManager,
                            user_with_account: Callable[[str], UserWithAccountData], db_session: Session):
        user_data = user_with_account(role="ROLE_CREDIT_SECRET")
        request = CreditRequest(accountId=user_data.account_id, amount=5000, termMonths=12)
        response = api_manager.user_steps.credit(request, user_data.user)

        assert response.amount == request.amount, "Сумма кредита в ответе не совпадает"
        assert response.balance == request.amount, "Баланс счета не соответствует сумме кредита"

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)

        assert credit_from_db.id == response.creditId, "Созданного кредита нет в БД"

    def test_one_credit_per_account_request(self, api_manager,
                                            user_with_credit_on_first_account: Callable[
                                                [float, int], UserWithCreditOnFirstAccountData]):
        user_data = user_with_credit_on_first_account(amount=5000, termMonths=12)
        request = CreditRequest(accountId=user_data.account2_id, amount=5000, termMonths=12)
        api_manager.user_steps.second_credit_per_user(request, user_data.user)

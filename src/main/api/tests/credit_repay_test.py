from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_response import CreditResponse


@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay(self, api_manager: ApiManager,
                          user_with_credit: Callable[[float, int], tuple[CreateUserRequest, int, CreditResponse]],
                          db_session: Session):
        user, account_id, credit = user_with_credit(amount=5000, term_months=12)
        credit_repay_request = CreditRepayRequest(accountId=account_id, creditId=credit.creditId, amount=credit.amount)
        response = api_manager.user_steps.credit_repay(credit_repay_request, user)
        assert response.amountDeposited == credit_repay_request.amount
        credit_from_db = Credit.get_credit_by_id(db_session, credit_repay_request.creditId)
        assert credit_from_db.amount == credit_repay_request.amount, "В БД указана неверная сумма погашения"
        assert credit_from_db.balance == 0, "В БД поле суммы кредита не очищено"

    @pytest.mark.parametrize("amount", [4999, 5001])
    def test_credit_repay_invalid_amount(self, api_manager: ApiManager,
                                         user_with_credit: Callable[
                                             [float, int], tuple[CreateUserRequest, int, CreditResponse]],
                                         amount: float, db_session: Session):
        user, account_id, credit = user_with_credit(amount=5000, term_months=12)
        credit_repay_request = CreditRepayRequest(accountId=account_id, creditId=credit.creditId, amount=amount)
        api_manager.user_steps.credit_repay_invalid(credit_repay_request, user)
        credit_from_db = Credit.get_credit_by_id(db_session, credit_repay_request.creditId)
        assert credit_from_db.balance != 0, "Кредит погашен, ошибка"

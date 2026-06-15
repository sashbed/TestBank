from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.fixtures.fixture_models import UserWithCreditData
from src.main.api.models.credit_repay_request import CreditRepayRequest


@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay(self, api_manager: ApiManager,
                          user_with_credit: Callable[[float, int], UserWithCreditData],
                          db_session: Session):
        credit_data = user_with_credit(amount=5000, term_months=12)
        credit_repay_request = CreditRepayRequest(accountId=credit_data.account_id,
                                                  creditId=credit_data.credit.creditId,
                                                  amount=credit_data.credit.amount)
        response = api_manager.user_steps.credit_repay(credit_repay_request, credit_data.user)

        assert response.amountDeposited == credit_repay_request.amount, "Внесенная сумма при погашении кредита не соответствует запрошенной"

        credit_from_db = Credit.get_credit_by_id(db_session, credit_repay_request.creditId)

        assert credit_from_db.amount == credit_repay_request.amount, "В БД указана неверная сумма погашения"
        assert credit_from_db.balance == 0, "В БД поле суммы кредита не очищено"

    @pytest.mark.parametrize("amount", [4999, 5001])
    def test_credit_repay_invalid_amount(self, api_manager: ApiManager,
                                         user_with_credit: Callable[[float, int], UserWithCreditData],
                                         amount: float, db_session: Session):
        credit_data = user_with_credit(amount=5000, term_months=12)
        credit_repay_request = CreditRepayRequest(accountId=credit_data.account_id,
                                                  creditId=credit_data.credit.creditId, amount=amount)
        api_manager.user_steps.credit_repay_invalid(credit_repay_request, credit_data.user)
        credit_from_db = Credit.get_credit_by_id(db_session, credit_repay_request.creditId)

        assert credit_from_db.balance != 0, "Кредит погашен, ошибка"

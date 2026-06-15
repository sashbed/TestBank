from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.fixtures.fixture_models import UserWithAccountData
from src.main.api.models.deposit_request import DepositRequest


@pytest.mark.api
class TestDeposit:
    def test_deposit(self, api_manager: ApiManager, user_with_account: Callable[[str], UserWithAccountData],
                     db_session: Session):
        user_data = user_with_account()
        deposit = DepositRequest(accountId=user_data.account_id, amount=5121)
        response = api_manager.user_steps.deposit(deposit, user_data.user)

        assert response.balance == deposit.amount, "Баланс после пополнения не соответствует сумме депозита"

        balance_of_account_from_db = Account.get_account_by_id(db_session, user_data.account_id)

        assert balance_of_account_from_db.id == deposit.accountId, "В БД неверно записан id аккаунта"

    @pytest.mark.parametrize(
        "deposit_amount",
        [999, 9001]
    )
    def test_deposit_invalid_amount(self, deposit_amount: float, api_manager: ApiManager,
                                    user_with_account: Callable[[str], UserWithAccountData]):
        user_data = user_with_account()
        deposit = DepositRequest(accountId=user_data.account_id, amount=deposit_amount)
        api_manager.user_steps.deposit_invalid(deposit, user_data.user)

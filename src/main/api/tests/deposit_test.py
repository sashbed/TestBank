from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_request import DepositRequest


@pytest.mark.api
class TestDeposit:
    def test_deposit(self, api_manager: ApiManager, user_with_account: Callable[[str], tuple[CreateUserRequest, int]],
                     db_session: Session):
        user, account_id = user_with_account()
        deposit = DepositRequest(accountId=account_id, amount=5121)
        response = api_manager.user_steps.deposit(deposit, user)
        assert response.balance == deposit.amount

        balance_of_account_from_db = Account.get_account_by_id(db_session, account_id)
        assert balance_of_account_from_db.id == deposit.accountId, "В БД неверно записан id аккаунта"

    @pytest.mark.parametrize(
        "deposit_amount",
        [999, 9001]
    )
    def test_deposit_invalid_amount(self, deposit_amount: float, api_manager: ApiManager,
                                    user_with_account: Callable[[str], tuple[CreateUserRequest, int]]):
        user, account_id = user_with_account()
        deposit = DepositRequest(accountId=account_id, amount=deposit_amount)
        api_manager.user_steps.deposit_invalid(deposit, user)

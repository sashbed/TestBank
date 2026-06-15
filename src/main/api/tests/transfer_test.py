from typing import Callable
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction
from src.main.api.fixtures.fixture_models import UserWithDepositOnFirstAccountData
from src.main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:
    def test_transfer(self, api_manager: ApiManager,
                      user_with_deposit_on_first_account: Callable[[float, str], UserWithDepositOnFirstAccountData],
                      db_session: Session):
        user_data = user_with_deposit_on_first_account(amount=9000)
        transfer_request = TransferRequest(fromAccountId=user_data.account1_id, toAccountId=user_data.account2_id,
                                           amount=500)
        transfer_response = api_manager.user_steps.transfer(transfer_request, user_data.user)

        assert transfer_response.fromAccountIdBalance == user_data.balance - transfer_request.amount, "Баланс после перевода не соответствует ожидаемому"

        transaction_from_db = Transaction.get_transaction_by_to_account_id(db_session, transfer_response.toAccountId)

        assert transaction_from_db.to_account_id == transfer_request.toAccountId, "В БД неверно записан id аккаунта получателя"
        assert transaction_from_db.amount == transfer_request.amount, "Сумма перевода в БД неверная"

    def test_transfer_invalid_amount(self, api_manager: ApiManager,
                                     user_with_deposit_on_first_account: Callable[
                                         [float, str], UserWithDepositOnFirstAccountData],
                                     db_session: Session):
        user_data = user_with_deposit_on_first_account(amount=9000)
        transfer_request = TransferRequest(fromAccountId=user_data.account1_id, toAccountId=user_data.account2_id,
                                           amount=9001)
        api_manager.user_steps.transfer_invalid(transfer_request, user_data.user)

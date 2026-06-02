from typing import Callable

import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:
    def test_transfer(self, api_manager: ApiManager, create_account_request: Callable[[CreateUserRequest], int],
                      user_with_account: Callable[[str], tuple[CreateUserRequest, int]], db_session: Session):
        user, account1_id = user_with_account()
        account2_id = create_account_request(user)
        deposit = DepositRequest(accountId=account1_id, amount=9000)
        deposit_response = api_manager.user_steps.deposit(deposit, user)
        transfer_request = TransferRequest(fromAccountId=account1_id, toAccountId=account2_id, amount=500)
        transfer_response = api_manager.user_steps.transfer(transfer_request, user)
        assert transfer_response.fromAccountIdBalance == deposit_response.balance - transfer_request.amount

        transaction_from_db = Transaction.get_transaction_by_to_account_id(db_session, transfer_response.toAccountId)
        assert transaction_from_db.to_account_id == transfer_request.toAccountId, "В БД неверно записан id аккаунта получателя"
        assert transaction_from_db.amount == transfer_request.amount, "Сумма перевода в БД неверная"

    def test_transfer_invalid_amount(self, api_manager: ApiManager,
                                     create_account_request: Callable[[CreateUserRequest], int],
                                     user_with_account: Callable[[str], tuple[CreateUserRequest, int]],
                                     db_session: Session):
        user, account1_id = user_with_account()
        account2_id = create_account_request(user)
        deposit = DepositRequest(accountId=account1_id, amount=9000)
        api_manager.user_steps.deposit(deposit, user)
        transfer_request = TransferRequest(fromAccountId=account1_id, toAccountId=account2_id, amount=9001)
        api_manager.user_steps.transfer_invalid(transfer_request, user)

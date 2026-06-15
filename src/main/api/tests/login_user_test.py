from typing import Callable
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest


@pytest.mark.api
class TestUserLogin:
    def test_login_admin(self, api_manager: ApiManager):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(login_user_request)

        assert login_user_request.username == response.user.username, "Username при входе администратора не совпадает"
        assert response.user.role == "ROLE_ADMIN", "Роль при входе администратора должна быть ROLE_ADMIN"

    def test_login_user(self, api_manager: ApiManager, create_user_request: Callable[[str], CreateUserRequest]):
        user = create_user_request()
        response = api_manager.admin_steps.login_user(user)

        assert user.username == response.user.username, "Username при входе пользователя не совпадает"
        assert response.user.role == "ROLE_USER", "Роль при входе пользователя должна быть ROLE_USER"

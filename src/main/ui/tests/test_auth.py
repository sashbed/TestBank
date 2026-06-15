from playwright.sync_api import expect
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.login_steps import LoginSteps
from src.main.ui.utils.constants import Urls


def test_auth(page):
    steps = LoginSteps(page)
    catalog_steps = CatalogSteps(page)
    steps.open_login_page().login("standard_user","secret_sauce")
    assert catalog_steps.get_product_count() > 0, "Ожидаем товары на странице каталога"

def test_auth_locked_out_user(page):
    steps = LoginSteps(page)
    steps.open_login_page().login("locked_out_user","secret_sauce")

    error_text = steps.login_page.get_error_text()
    assert "locked out" in error_text, "Ожидаем сообщение о заблокированном пользователе"


def test_logout(page):
    login_steps = LoginSteps(page)
    catalog_steps = CatalogSteps(page)

    login_steps.open_login_page().login("standard_user","secret_sauce")
    assert catalog_steps.get_product_count() > 0, "Ожидаем товары на странице каталога"

    catalog_steps.logout()
    expect(page).to_have_url(Urls.BASE), "Ожидаем возврат на страницу логина"


def test_logout_visual_user(page):
    login_steps = LoginSteps(page)
    catalog_steps = CatalogSteps(page)

    login_steps.open_login_page().login("visual_user","secret_sauce")
    assert catalog_steps.get_product_count() > 0, "Ожидаем товары на странице каталога"

    catalog_steps.logout()
    expect(page).to_have_url(Urls.BASE), "Ожидаем возврат на страницу логина"


import allure
from src.main.ui.pages.checkout_page import CheckoutPage
from playwright.sync_api import Page

class CheckoutSteps:
    def __init__(self, page: Page):
        self.page = page
        self.checkout = CheckoutPage(page)

    @allure.step("Заполняем информацию о покупателе: {first_name},{last_name},{zipcode}")
    def checkout_information(self,first_name:str,last_name:str,zipcode:str):
        self.checkout.checkout_information(first_name,last_name,zipcode)
        return self

    @allure.step("Завершаем покупку")
    def finish_checkout_success(self):
        self.checkout.finish_checkout_success()
        return self

    @allure.step("Получает текст ошибки при чекуате")
    def get_error_text(self) -> str:
        return self.checkout.get_error_text()

    @allure.step("Получает текст об успешной покупке")
    def get_success_text(self) -> str:
        return self.checkout.get_success_text()

    @allure.step("Получаем итоговый список товаров")
    def get_item_total(self) -> float:
        return self.checkout.get_item_total()

    @allure.step("Получаем итоговую сумму товаров")
    def get_total(self) -> float:
        return self.checkout.get_total()

    @allure.step("Получаем итоговую сумму товаров с налогами")
    def get_sum_item_total_and_tax(self)->float:
        return self.checkout.get_sum_item_total_and_tax()
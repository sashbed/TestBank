from playwright.sync_api import Page

class CheckoutPage:

    def __init__(self,page:Page):
        self.page = page
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        self.zip_input = page.get_by_placeholder("Zip/Postal Code")
        self.button_continue = page.locator("#continue")
        self.error_message = page.locator("[data-test='error']")
        self.button_finish = page.locator("#finish")
        self.item_total = page.locator(".summary_subtotal_label")
        self.tax = page.locator(".summary_tax_label")
        self.total = page.locator(".summary_total_label")
        self.success_message = page.locator(".complete-header")


    def checkout_information(self,first_name:str,last_name:str,zipcode:str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.zip_input.fill(zipcode)
        self.button_continue.click()

    def finish_checkout_success(self):
        self.button_finish.click()

    def get_error_text(self) -> str:
        return self.error_message.inner_text()

    def get_success_text(self) -> str:
        return self.success_message.inner_text()

    def get_item_total(self) -> float:
        return float(self.item_total.inner_text().split("$")[1])

    def get_total(self) -> float:
        return float(self.total.inner_text().split("$")[1])

    def get_sum_item_total_and_tax(self)->float:
        item_total = float(self.item_total.inner_text().split("$")[1])
        tax = float(self.tax.inner_text().split("$")[1])
        return round(tax + item_total,2)



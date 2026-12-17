import allure
from playwright.sync_api import expect


class AuthPage:
    def __init__(self, page):
        self.page = page
        self.sign_in_link = page.get_by_role(
            "link", name="Hello, sign in Account & Lists"
        )
        self.username_field = page.get_by_role(
            "textbox", name="Enter mobile number or email"
        )
        self.continue_button = page.get_by_role("button", name="Continue")
        self.password_field = page.get_by_role("textbox", name="Password")
        self.sign_in_button = page.get_by_role("button", name="Sign in")
        self.cart_link = page.get_by_role("link", name="items in cart")

    @allure.step("Sign in to Amazon")
    def sign_in(self, username, password):
        self.sign_in_link.click()
        self.username_field.fill(username)
        self.continue_button.click()
        self.password_field.fill(password)
        self.sign_in_button.click()

    @allure.step("Validate cart link is visible")
    def validate_cart_link_visibility(self):
        expect(self.cart_link).to_be_visible()

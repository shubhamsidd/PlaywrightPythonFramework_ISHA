import re

import allure
from playwright.sync_api import expect


class ShoppingCartPage:
    def __init__(self, page):
        self.page = page
        self.cartLink = page.locator("#nav-cart")
        self.activeCart = page.locator("#activeCartViewForm")

    @allure.step("Open the shopping cart from the top navigation")
    def openCart(self):
        self.cartLink.click()
        expect(self.page).to_have_url(
            re.compile(r"https://www\.amazon\.in/gp/cart/view\.html(?:\?.*)?$"),
            timeout=10000,
        )

    @allure.step("Validate the product is present in the shopping cart")
    def validateProductIsInCart(self, productName):
        expect(self.activeCart).to_be_visible(timeout=10000)
        expect(self.activeCart).to_contain_text(productName, timeout=10000)

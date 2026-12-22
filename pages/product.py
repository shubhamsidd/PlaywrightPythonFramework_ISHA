import allure
from playwright.sync_api import Page, expect


class ProductPage:
    def __init__(self, page):
        self.page = page
        self.productTitle = page.locator(('//div[@data-cy="title-recipe"]/a')[1])
        self.addToCartButton = page.locator('(//input[@name="submit.addToCart"])[1]')

    @allure.step("Get the product name")
    def getProductName(self):
        expect(self.productTitle).to_be_visible(timeout=20000)
        return self.productTitle.inner_text().strip()

    @allure.step("Add the product to the cart")
    def addToCart(self):
        expect(self.addToCartButton).to_be_visible(timeout=20000)
        self.addToCartButton.click()

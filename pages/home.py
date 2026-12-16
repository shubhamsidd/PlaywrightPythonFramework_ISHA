
import allure
from playwright.sync_api import expect

class Homepage:
    def __init__(self, page):
        self.page = page
        self.searchBox = page.get_by_role("searchbox", name="Search Amazon.in")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)
        self.amazonLogo = page.get_by_role("link", name="Amazon.in")
        self.cartIcon = page.get_by_role("link", name="items in cart")

    @allure.step("Fill the data in search box")
    def fillTheDataInSeachBox(self, product):
        self.searchBox.fill(product)

    @allure.step("clickOnGoBtn")
    def clickOnGoButton(self):
        self.goBtn.click()

    @allure.step("fillTheDataInSearchBox")
    def validateAmazonLogo(self):
        expect(self.amazonLogo).to_be_visible(timeout=3000)

    @allure.step("validateSerachBoxVisibility")
    def validateSearchBoxVisiblity(self):
        expect(self.searchBox).to_be_visible(timeout=3000)
        
    @allure.step("validateCartIconVisibility")
    def validateCartIconVisiblity(self):
        expect(self.cartIcon).to_be_visible(timeout=3000)
import allure
from playwright.sync_api import expect

class ResultsPage:
    def __init__(self,page):
        self.page = page
        self.resultsHeader = page.get_by_role("heading", name="Results", exact=True)
        self.popularText = page.get_by_text("Popular Shopping Ideas")
        self.eligiblityoffreeDalText = page.get_by_text("Eligible for Free Delivery")
        self.brandtext = page.get_by_text("Brands", exact=True)

    @allure.step("validateTheVisibilityOfResultText")
    def validateTheVisiblityOfResultText(self):
        expect(self.resultsHeader).to_be_visible(timeout=3000)

    @allure.step("validateTheVisibilityOfPopularText")
    def validateTheVisiblityOfPopularText(self):
        expect(self.popularText).to_be_visible(timeout=3000)

    @allure.step("validateTheVisibilityOfEligibilityOfFreeDelText")
    def validateTheVisiblityOfeligiblityoffreeDalTextt(self):
        expect(self.eligiblityoffreeDalText).to_be_visible(timeout=3000)

    @allure.step("validateTheVisibilityOfbrandsText")
    def validateTheVisiblityOfbrandstext(self):
        expect(self.brandtext).to_be_visible(timeout=3000)

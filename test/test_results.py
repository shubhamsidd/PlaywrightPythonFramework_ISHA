from playwright.sync_api import Page, expect

from pages.home import Homepage
from pages.results import ResultsPage


def test_validateNavigationToTheResultsScreen(page : Page, applicationNavigation):
    Homepageobj = Homepage(page)
    resultsobj = ResultsPage(page)

    Homepageobj.fillTheDataInSeachBox()
    Homepageobj.clickOnGoButton()
    resultsobj.validateTheVisiblityOfResultText()

def test_validateTheResultsSideBar(page : Page, applicationNavigation):
    page.get_by_role("searchbox", name="Search Amazon.in").click()
    page.get_by_role("searchbox", name="Search Amazon.in").fill("iphone")
    page.get_by_role("button", name="Go", exact=True).click()
    expect(page.get_by_text("Popular Shopping Ideas")).to_be_visible(timeout=3000)
    expect(page.get_by_text("Eligible for Free Delivery")).to_be_visible(timeout=2000)
    expect(page.get_by_text("Brands", exact=True)).to_be_visible(timeout=2000)

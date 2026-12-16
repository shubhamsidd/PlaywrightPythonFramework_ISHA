from playwright.sync_api import Page, expect

from pages.home import Homepage
from pages.results import ResultsPage


def test_validateNavigationToTheResultsScreen(page : Page, applicationNavigation):
    Homepageobj = Homepage(page)
    resultsobj = ResultsPage(page)

    Homepageobj.fillTheDataInSeachBox("Ihone")
    Homepageobj.clickOnGoButton()
    resultsobj.validateTheVisiblityOfResultText()

def test_validateTheResultsSideBar(page : Page, applicationNavigation, Homepageobj):
    Homepageobj.fillTheDataInSeachBox("Samsung")
    Homepageobj.clickOnGoButton()

    resultsobj = ResultsPage(page)
    resultsobj.validateTheVisiblityOfPopularText()
    resultsobj.validateTheVisiblityOfeligiblityoffreeDalTextt()
    resultsobj.validateTheVisiblityOfbrandstext()

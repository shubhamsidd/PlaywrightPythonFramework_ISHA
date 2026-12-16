
import pytest
from playwright.sync_api import Page, expect

from pages.home import Homepage


@pytest.mark.smoke
def test_homeUI(page : Page, applicationNavigation):
    expect(page).to_have_title("Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in")



def test_validationHomeScreenElements(page : Page, applicationNavigation):
    homePageobj = Homepage(page)
    homePageobj.validateAmazonLogo()
    homePageobj.validateSearchBoxVisiblity()
    homePageobj.validateCartIconVisiblity()

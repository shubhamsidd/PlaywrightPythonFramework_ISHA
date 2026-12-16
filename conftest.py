import pytest

from config import BASE_URL
from pages.home import Homepage

@pytest.fixture()
def applicationNavigation(page):
    page.goto(BASE_URL)

@pytest.fixture()
def Homepageobj(page):
    obj1 = Homepage(page)
    return obj1
import pytest

from config import BASE_URL

@pytest.fixture()
def applicationNavigation(page):
    page.goto(BASE_URL)

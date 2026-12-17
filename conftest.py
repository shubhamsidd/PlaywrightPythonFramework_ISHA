import allure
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

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    status = outcome.get_result()
    if status.failed:
        page = item.funcargs.get("page")

        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="Error Screen",
                attachment_type=allure.attachment_type.PNG
            )
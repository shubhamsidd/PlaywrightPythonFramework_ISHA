

import pytest
from playwright.sync_api import Page

from pages.auth import AuthPage
from utils.dataHandling import jsonHandling


@pytest.mark.auth
def test_login_with_valid_credentials(page: Page, applicationNavigation):
    creds = jsonHandling('data\\creds.json')
    username = creds["positiveCreds"]["username"]
    password = creds["positiveCreds"]["password"]
    
    auth_page = AuthPage(page)
    auth_page.sign_in(username, password)
    auth_page.validate_cart_link_visibility()

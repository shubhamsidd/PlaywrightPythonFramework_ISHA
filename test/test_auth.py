

import pytest
from playwright.sync_api import Page

from pages.auth import AuthPage


# @pytest.mark.skipif(
#     not os.getenv("AMAZON_USERNAME") or not os.getenv("AMAZON_PASSWORD"),
#     reason="Set AMAZON_USERNAME and AMAZON_PASSWORD to run the Amazon login test.",
# )

def test_login_with_valid_credentials(page: Page, applicationNavigation):
    username = "trainingplaywright@gmail.com"
    password = "Welcome@04"
    auth_page = AuthPage(page)
    auth_page.sign_in(username, password)
    auth_page.validate_cart_link_visibility()

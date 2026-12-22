import pytest
from playwright.sync_api import Page

from pages.home import Homepage
from pages.product import ProductPage
from pages.results import ResultsPage
from pages.shoppingCart import ShoppingCartPage


@pytest.mark.skip
def test_search_iphone_add_to_cart_and_validate_cart_item(
    page: Page, applicationNavigation
):
    homepage = Homepage(page)
    results_page = ResultsPage(page)
    product_page = ProductPage(page)
    shopping_cart_page = ShoppingCartPage(page)

    homepage.fillTheDataInSeachBox("iPhone")
    homepage.clickOnGoButton()
    results_page.openFirstProduct()

    product_name = product_page.getProductName()
    assert "iphone" in product_name.casefold(), (
        f"Expected an iPhone product, but found: {product_name}"
    )
    product_page.addToCart()
    shopping_cart_page.openCart()
    shopping_cart_page.validateProductIsInCart(product_name)

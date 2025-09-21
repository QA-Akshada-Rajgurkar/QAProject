import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.sanity
def test_add_to_cart(driver):
    # Login first
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    # Add first product to cart
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_index(0)

    # Go to cart and verify
    inventory_page.go_to_cart()
    cart_page = CartPage(driver)
    cart_items = cart_page.get_cart_items()

    assert len(cart_items) == 1
    assert "Sauce Labs" in cart_items[0]  # Example: product name contains 'Sauce Labs'

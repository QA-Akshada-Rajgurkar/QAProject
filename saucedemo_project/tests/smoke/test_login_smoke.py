import pytest
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.load()  # Assuming LoginPage has a load() method to open URL
    login_page.login("standard_user", "secret_sauce")

    # Verify successful login by checking URL or page element
    assert "inventory.html" in driver.current_url

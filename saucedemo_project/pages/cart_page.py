from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    # Locators
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.cart_button")

    # Actions
    def get_cart_items(self):
        return [item.text for item in self.driver.find_elements(*self.CART_ITEMS)]

    def remove_item_by_index(self, index=0):
        remove_buttons = self.driver.find_elements(*self.REMOVE_BUTTON)
        if index < len(remove_buttons):
            remove_buttons[index].click()

    def proceed_to_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

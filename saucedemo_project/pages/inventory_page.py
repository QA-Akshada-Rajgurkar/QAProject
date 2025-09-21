from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    # Locators
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.btn_inventory")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")

    # Actions
    def add_product_to_cart_by_index(self, index=0):
        products = self.driver.find_elements(*self.ADD_TO_CART_BUTTON)
        if index < len(products):
            products[index].click()

    def get_all_product_names(self):
        return [p.text for p in self.driver.find_elements(*self.PRODUCT_NAME)]

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()
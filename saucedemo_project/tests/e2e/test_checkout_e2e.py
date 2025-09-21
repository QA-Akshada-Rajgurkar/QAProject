# checkout_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FINISH_BUTTON = (By.ID, "finish")

    def finish_checkout(self):
        # Wait up to 10 seconds until the Finish button is clickable
        wait = WebDriverWait(self.driver, 10)
        finish_btn = wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON))
        finish_btn.click()
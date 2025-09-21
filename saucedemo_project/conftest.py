import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


@pytest.fixture
def driver():
    # Specify path to chromedriver
    service = Service("C:\\Users\\chromedriver-win64\\chromedriver.exe")

    # Create Chrome driver
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    yield driver  # pass driver to test

    driver.quit()

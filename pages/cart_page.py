import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import BASE_URL, PRODUCT_NAME, WAIT_SECONDS


class CartPage:

    checkout_button = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def open(self):
        self.driver.get(f"{BASE_URL}/cart")
        time.sleep(2)

    def refresh_and_open_cart(self):
        self.driver.refresh()
        time.sleep(2)
        if not self.has_product():
            self.open()

    def has_product(self):
        body = self.driver.find_element(By.TAG_NAME, "body").text
        if "cart is empty" in body.lower() or "currently empty" in body.lower():
            return False
        return PRODUCT_NAME in body

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.checkout_button)).click()

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import PRODUCT_URL, WAIT_SECONDS


class InventoryPage:

    add_to_cart_button = (By.ID, "add")
    my_cart_link = (By.CSS_SELECTOR, "a[href='/cart']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def open_product(self):
        self.driver.get(PRODUCT_URL)

    def add_product_to_cart(self):
        self.open_product()
        btn = self.wait.until(EC.element_to_be_clickable(self.add_to_cart_button))
        self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(2)

    def refresh_and_click_my_cart(self):
        """After add to cart: refresh page, then click My Cart."""
        self.driver.refresh()
        time.sleep(2)

        cart = self.wait.until(EC.element_to_be_clickable(self.my_cart_link))
        self.driver.execute_script("arguments[0].click();", cart)
        time.sleep(2)

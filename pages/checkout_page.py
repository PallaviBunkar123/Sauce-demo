from selenium.webdriver.support.ui import WebDriverWait

from utils.config import WAIT_SECONDS


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def is_loaded(self):
        self.wait.until(lambda d: "checkout" in d.current_url)
        return "checkout" in self.driver.current_url

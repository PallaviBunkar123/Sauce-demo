from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import BASE_URL, TEST_EMAIL, TEST_PASSWORD, WAIT_SECONDS


class LoginPage:

    email_input = (By.ID, "customer_email")
    password_input = (By.ID, "customer_password")
    sign_in_button = (By.CSS_SELECTOR, "input[value='Sign In']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def open(self):
        self.driver.get(f"{BASE_URL}/account/login")

    def login(self, email=TEST_EMAIL, password=TEST_PASSWORD):
        self.open()

        email_field = self.wait.until(EC.presence_of_element_located(self.email_input))
        email_field.clear()
        email_field.send_keys(email)

        pwd = self.driver.find_element(*self.password_input)
        pwd.clear()
        pwd.send_keys(password)

        self.driver.find_element(*self.sign_in_button).click()

    def wait_for_manual_captcha(self):
        print("\n" + "=" * 50)
        print("  Solve CAPTCHA in Chrome if you see it.")
        print("  When logged in, press ENTER here...")
        print("=" * 50)
        input()

    def is_logged_in(self):
        return "/account/login" not in self.driver.current_url

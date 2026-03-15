from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    email = (By.ID, "email")
    password = (By.ID, "password")
    login_submit = (By.ID, "login-btn")
    ERROR_MESSAGE = (By.XPATH, "//div[@class='invalid-feedback']")

    def login(self, email, password):
        self.wait.until(EC.visibility_of_element_located(self.email)).send_keys(email)
        self.wait.until(EC.visibility_of_element_located(self.password)).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.login_submit)).click()

    def is_error_displayed(self):
        try:
            self.driver.find_element(*self.ERROR_MESSAGE)
            return True
        except:
            return False

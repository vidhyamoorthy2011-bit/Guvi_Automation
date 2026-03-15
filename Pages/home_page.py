from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    URL = "https://www.guvi.in/"
    login_button = (By.ID, "login-btn")
    signup_button = (By.XPATH, "//button[text()='Sign up']")

    dobby_chatbot = (By.XPATH, "//span[@id='zs_fl_chat']")

    def open(self):
        self.driver.get(self.URL)

    def get_title(self):
        return self.driver.title

    def is_login_button_visible(self):
        return self.driver.find_element(*self.login_button).is_displayed()

    def click_login(self):
        self.driver.maximize_window()
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()

    def is_signup_button_visible(self):
        return self.driver.find_element(*self.signup_button).is_displayed()

    def click_signup(self):
        self.driver.maximize_window()
        self.wait.until(EC.element_to_be_clickable(self.signup_button)).click()

    #Menu item locator
    def get_menu_item_locator(self, item_name):
        return (By.XPATH, f"//*[normalize-space()='{item_name}']")

    def is_menu_item_visible(self, item_name):
        locator = self.get_menu_item_locator(item_name)
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except:
            return False


    def click_menu_item(self, item_name):
        locator = self.get_menu_item_locator(item_name)
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
            return True
        except:
            return False

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def is_chatbot_visible(self):
        self.scroll_to_bottom ()
        try:
            self.wait.until(EC.presence_of_element_located(self.dobby_chatbot))
        except:
            return False

        try:
            return self.wait.until(EC.visibility_of_element_located(self.dobby_chatbot))
        except:
            return False



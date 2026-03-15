from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)


    profile_icon = (By.XPATH, "//img[contains(@class, 'gravatar')]//parent::div")

    logout_button = (By.XPATH, "(//p[normalize-space()='Sign Out']/ancestor::div[@id='signout'])[1]")



    def logout(self):
        #step 1: click the profile icon
        self.wait.until(EC.element_to_be_clickable(self.profile_icon)).click()

        #step 2: wait for "Sign Out" to appear
        logout = self.wait.until(EC.presence_of_element_located(self.logout_button))

        #Step 3: Use JS click to avoid overlay issues
        self.driver.execute_script("arguments[0].click();", logout)

    def is_logged_in(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.profile_icon))
        except:
            return False



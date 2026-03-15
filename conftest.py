import pytest
from selenium import webdriver

from utils.driver_factory import get_driver
from Pages.home_page import HomePage
from Pages.login_page import LoginPage
from Pages.dashboard_page import DashboardPage

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def pages(driver):
    return {
        "home": HomePage(driver),
        "login": LoginPage(driver),
        "dashboard": DashboardPage(driver)
    }


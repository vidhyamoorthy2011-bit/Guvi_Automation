import pytest
from utils.testdata import (
      valid_login_data,
      invalid_login_data,
)

#Test case 1 - URL Launch
def test_url(driver, pages):
    home = pages["home"]
    home.open()
    assert "guvi" in driver.current_url

#Test case 2 - Title validation
def test_page_title(driver, pages):
    home = pages["home"]
    home.open()
    title = home.get_title()
    assert "HCL GUVI" in title

#Test case 3 - Login button visible
def test_login_button_visible(driver, pages):
    home = pages["home"]
    home.open()
    assert home.is_login_button_visible()

#Test case 4 - Signup button visible
def test_signup_button_visible(driver, pages):
    home = pages["home"]
    home.open()
    assert home.is_signup_button_visible()

#Test case 5 - Signup Navigation
def test_signup_navigation(driver, pages):
    home = pages["home"]
    home.open()
    home.click_signup()
    assert "Sign Up" in pages["home"].driver.title

#Test case 6 - Valid Login
@pytest.mark.parametrize("email,password", valid_login_data)

def test_valid_login(driver, pages, email, password):
    home = pages["home"]
    login = pages["login"]
    dashboard = pages["dashboard"]

    home.open()
    home.click_login()
    login.login(email, password)

    assert dashboard.is_logged_in()

#Test Case 7 - Invalid Login
@pytest.mark.parametrize("email,password", invalid_login_data)

def test_invalid_login(driver, pages, email, password):
    home = pages["home"]
    login = pages["login"]

    home.open()
    home.click_login()
    login.login(email, password)

    assert login.is_error_displayed()

#Test case 8 - Menu items
@pytest.mark.parametrize("email,password", valid_login_data)
def test_menu_item(driver, pages, email, password):
    home = pages["home"]
    login = pages["login"]
    dashboard = pages["dashboard"]

    home.open()
    home.click_login()
    login.login(email, password)
    assert dashboard.is_logged_in()

    menu_items = ["LIVE Classes", "Courses", "Practice"]
    for item in menu_items:
        assert home.is_menu_item_visible(item), f"{item} is not visible in the header"
        assert home.click_menu_item(item), f"{item} is not clickable"


#Test Case 9 - Chatbot visible
def test_chatbot_visible(driver, pages):
    home = pages["home"]
    login = pages["login"]
    dashboard = pages["dashboard"]

    home.open()

    assert home.is_chatbot_visible()

#Test case 10 - Logout validation
@pytest.mark.parametrize("email,password", valid_login_data)
def test_logout(driver, pages, email, password):
    home = pages["home"]
    login = pages["login"]
    dashboard = pages["dashboard"]

    home.open()
    home.click_login()
    login.login(email, password)

    assert dashboard.is_logged_in()

    dashboard.logout()

    #after logout user returns to homepage
    assert home.driver.current_url == "https://www.guvi.in/"








from playwright.sync_api import expect
from Task_17th.pages.login_page import LoginPage
from Task_17th.utils.config import BASE_URL, HOMEPAGE_URL, username, password, INVALID_USER, INVALID_PASS

def test_successful_login(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    login.login(username, password)
    expect(page).to_have_url(HOMEPAGE_URL)
    login.click_pop_button()
    login.logout()

def test_unsuccessful_login(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    login.login(INVALID_USER, INVALID_PASS)
    assert "Invalid login" in login.get_error_login()

def test_validate_input_boxes(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    login.validate_input_boxes()

def test_validate_login_button(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    login.validate_login_button()

def test_logout_button(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    login.login(username, password)
    login.click_pop_button()
    login.logout()
    expect(page).to_have_url(BASE_URL)
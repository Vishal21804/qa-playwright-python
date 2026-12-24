from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_valid_login(page: Page):
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.get_by_text("Products")).to_be_visible()


def test_invalid_password(page: Page):
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("standard_user", "wrong_pass")
    expect(login_page.error_banner).to_contain_text(
        "Username and password do not match"
    )


def test_invalid_username(page: Page):
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("wrong_user", "secret_sauce")
    expect(login_page.error_banner).to_contain_text(
        "Username and password do not match"
    )


def test_empty_fields(page: Page):
    login_page = LoginPage(page)
    login_page.load()
    login_page.login_button.click()
    expect(login_page.error_banner).to_contain_text("Username is required")


def test_locked_out_user(page: Page):
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.error_banner).to_contain_text("user has been locked out")

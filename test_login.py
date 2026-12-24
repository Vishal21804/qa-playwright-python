from playwright.sync_api import expect

BASE_URL = "https://www.saucedemo.com/"


def test_valid_login(page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(f"{BASE_URL}inventory.html")
    expect(page.get_by_text("Products")).to_be_visible()


def test_invalid_password(page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("wrong_pass")
    page.get_by_role("button", name="Login").click()

    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username and password do not match"
    )


def test_empty_fields(page):
    page.goto(BASE_URL)
    page.get_by_role("button", name="Login").click()

    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username is required"
    )


def test_locked_out_user(page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    expect(page.locator("[data-test='error']")).to_contain_text(
        "locked out", ignore_case=True
    )

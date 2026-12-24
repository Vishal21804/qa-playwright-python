def test_homepage_title(page):
    page.goto("https://www.saucedemo.com/")
    assert "Swag Labs" in page.title()

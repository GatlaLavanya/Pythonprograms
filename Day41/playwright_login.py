from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")
    expected_url="https://www.saucedemo.com/inventory.html"
    actual_url=page.url
    if actual_url== expected_url:
        print("url validation passed")
    else:
        print("url validation failed")
    page.screenshot(path="saucedemo_homepage.png")
    print("screenshot capture")
    browser.close()
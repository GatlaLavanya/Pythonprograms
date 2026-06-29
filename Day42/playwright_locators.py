from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://www.saucedemo.com/")
    page.get_by_role("textbox",name="username").fill("standard_user")
    page.get_by_role("textbox",name="password").fill("secret_sauce")
    page.get_by_role("button",name="login").click()
    products_title=page.locator(".title").text_content()
    if products_title == "Products":
      print("product validation passed")
    else:
      print("products validation failed")
    print("page title:",page.title())
    page.screenshot(path="products_page.png")
    print("screenshot captured")
    browser.close()


from pages.login_page import LoginPage
from pages.products_page import ProductPage
def test_successful_login(page):
    page.goto("")
    login_page=LoginPage(page)
    login_page.login("standard_user","secret_sauce")
    Products_Page  = ProductPage(page)
    Products_Page.get_products_text() == "Products"
    page.screenshot(path="screenshots/products_page.png")
    
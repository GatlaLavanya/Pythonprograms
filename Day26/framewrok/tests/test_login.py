from selenium import webdriver
from pages.login_page import Loginpage
def test_login_sucess(setup):
    driver=setup
    driver.get("https://www.saucedemo.com/")
    login_page=Loginpage(driver)
    login_page.login("standard_user","secret_sauce")
    actual_title=login_page.get_title_product()
    print("product title:",actual_title)
    assert actual_title == "Products"
    print("login test passed successful")
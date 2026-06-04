from selenium import webdriver
from pages.loginpage import LoginPage
from utilities.config_reader import configReader
def test_login_sucess(setup):
    driver = setup
    driver.get(configReader.get_url())
    loginpage = LoginPage(driver)
    loginpage.loginpage(
        configReader.get_username(),
        configReader.get_password()
    )
    actual_title = loginpage.get_product_title()
    print("product title:", actual_title)
    assert actual_title == "Products"
    print("login test passed successful")
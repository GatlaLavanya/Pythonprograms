from Pages.loginpage import LoginPage
#from utilities.utils import Utils
def test_login_success(setup):
    driver=setup
    driver.get("https://www.saucedemo.com/")
    loginpage=LoginPage(driver)
    loginpage.login("standard_user","secret_sauce")
    assert "saucedemo" in driver.current_url
    print("login successful")
    actual_title=loginpage.get_products_title()
    assert actual_title == "Products"
    print("product title validation")

from pages.loginpage import LoginPage
from utilities.utils import Utils
def test_login_success(setup):
    driver=setup
    driver.get("https://www.saucedemo.com/")
    assert Utils.validate_title(driver,"Swag Labs")
    print("title validation successful")
    loginpage=LoginPage(driver)
    loginpage.login("standard_user","secret_sauce")
    assert "saucedemo" in driver.current_url
    print("login successful")

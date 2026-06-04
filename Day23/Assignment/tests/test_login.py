import pytest
from selenium.webdriver.common.by import By
from utilities.excel_utils import get_login_data
@pytest.mark.parametrize("username,password,expected",get_login_data())
def test_login(setup,username,password,expected):
    driver=setup
    driver.get("https://www.saucedemo.com/")
    print(f"\nTesting with:")
    print(f"Username:{username}")
    print(f"password:{password}")
    driver.find_element(By.ID,"user-name").clear()
    driver.find_element(By.ID,"user-name").send_keys(username)
    driver.find_element(By.ID,"password").clear()
    driver.find_element(By.ID,"password").send_keys(password)
    driver.find_element(By.ID,"login-button").click()
    if "inventory" in driver.current_url:
        actual_result="success"
        print("login successful")
    else:
        actual_result="fail"
        print("login failed")
    assert actual_result== expected
    if actual_result=="success":
        driver.find_element(By.ID,"react-burger-menu-btn").click()
        driver.find_element(By.ID,"logout_sidebar_link").click()

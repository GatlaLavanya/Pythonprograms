import pytest
from selenium import webdriver
@pytest.mark.parametrize("username,password,expected",[("standard_user","secret_sauce",True),("wrong_user","wrong_pass",False)])
def test_login(driver,username,password,expected):
    driver.get("https://www.saucedemo.com/")
    print(f"\nTesting with username:{username}")
    print(f"Testing with password:{password}")
    driver.find_element("id","user-name").send_keys(username)
    driver.find_element("id","password").send_keys(password)
    driver.find_element("id","login-button").click()
    success="inventory"in driver.current_url
    assert success == expected
    print("Login successful")
                         
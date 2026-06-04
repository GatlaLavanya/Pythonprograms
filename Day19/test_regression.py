import pytest
from selenium import webdriver
@pytest.mark.regression
def test_login(setup):
    driver=setup
    driver.get("https://www.saucedemo.com/")
    driver.find_element("id","user-name").send_keys("standard_user")
    driver.find_element("id","password").send_keys("secret_sauce")
    driver.find_element("id","login-button").click()
    assert "inventory" in driver.current_url
    print("regression successful")
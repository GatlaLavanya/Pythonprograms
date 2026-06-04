import pytest 
from selenium import webdriver
from selenium.webdriver.common.by import By
from utilities.driver_factory import get_driver
from config.config import APP_URL
@pytest.mark.parametrize("browser",["chrome","firefox"])
def test_login(browser):
    driver=get_driver(browser)
    driver.get(APP_URL)
    driver.implicitly_wait(10)
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("secret_sauce")
    driver.find_element(By.ID,"login-button").click()
    assert "inventory" in driver.current_url.lower()
    print(f"Login successful on {browser}")
    driver.quit()

    
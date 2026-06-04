import time
import allure
from selenium.webdriver.common.by import By
@allure.title("product title validation:")
def test_login(setup):
    driver=setup
    driver.get("https://saucedemo.com/")
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("secret_sauce")
    driver.find_element(By.ID,"login-button").click()
    time.sleep(5)
    driver.save_screenshot("reports/screenshots/login.png")
    assert "inventory" in driver.current_url
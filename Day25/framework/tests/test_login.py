from selenium.webdriver.common.by import By
def test_login_failure(setup):
    driver=setup
    driver.get("https://saucedemo.com/")
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("wrong_password")
    driver.find_element(By.ID,"login-button").click()
    assert "inventory" not in driver.current_url
    driver.save_screenshot("reports/screenshot/manual.png")
    
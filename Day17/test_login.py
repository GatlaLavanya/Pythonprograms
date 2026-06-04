def test_login(driver):
    driver.get("https://www.saucedemo.com/")
    assert"Swag Labs" in driver.title
def test_login(driver):
    driver.get("https://www.google.com/")
    assert "Google" in driver.title




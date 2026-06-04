def test_sauce(driver):
    driver=driver
    driver.get("https://www.saucedemo.com/")
    assert"Swag Labs"in driver.title
    print("sauce demo validation successful")
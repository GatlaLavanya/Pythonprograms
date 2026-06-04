def test_google(driver):
    driver=driver
    driver.get("https://www.google.com/")
    assert "Google" in driver.title
    print("google validation successful")
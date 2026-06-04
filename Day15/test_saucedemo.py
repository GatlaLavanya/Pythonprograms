from selenium import webdriver
def test_sauce_title():
    driver=webdriver.Chrome()
    driver.get("https://saucedemo.com/")
    assert "Swag labs" in driver.title
    assert "saucedemo" in driver.current_url
    print("Title and URL validation successful")
    driver.quit()
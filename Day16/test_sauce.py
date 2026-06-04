from selenium import webdriver
def test_sauce():
    driver=webdriver.chrome()
    driver.get("https://saucedemo.com/")
    assert "Swag labs" in driver.title
    assert "saucedemo" in driver.current_url
    text=driver.find_element("classname","title").text
    assert text =="products"
# logo=driver.find_element("classname","login_logo")
#   assert logo.is_displayed()
    driver.quit()
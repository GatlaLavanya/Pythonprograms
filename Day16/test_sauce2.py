from selenium import webdriver
from selenium.webdriver.common.by import By
def test_sauce():
    driver=webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://saucedemo.com/")
    #assert "swag labs" in driver.title
    #print("Title validation successful")
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("secret_sauce")
    driver.find_element(By.ID,"login-button").click()
    assert "inventory" in driver.current_url
    print("login successful")
    product_text=driver.find_element(By.CLASS_NAME,"title").text
    assert product_text=="Products"
    print("products test validate")
    cart_icon=driver.find_element(By.CLASS_NAME,"shopping_cart_link")
    assert cart_icon.is_displayed()
    print("cart icom displayed")
    driver.quit()




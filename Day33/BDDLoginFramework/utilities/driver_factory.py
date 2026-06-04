from selenium import webdriver
def get_driver():
    driver=webdriver.chrome()
    driver.maximium_window()
    return driver
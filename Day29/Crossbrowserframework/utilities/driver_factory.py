from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from config.config import GRID_URL
def get_driver(browser):
    if browser.lower()=="chrome":
        options=ChromeOptions()
        driver=webdriver.Remote(command_executor=GRID_URL,options=options)
    elif browser.lower()=="firefox":
        options=ChromeOptions()
        driver=webdriver.Remote(command_executor=GRID_URL,options=options)
    else:
        raise Exception("browser not supported")
    driver.maximize_window()
    return driver
            

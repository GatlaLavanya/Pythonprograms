import pytest
from selenium import webdriver 
from utilities.config_reader import configReader
@pytest.fixture
def setup():
    browser = configReader.get_browser()
    if browser == "chrome":
        driver=webdriver.Chrome()
    elif browser =="edge":
        driver=webdriver.Edge()
    driver.maximize_window()
    yield driver
    driver.quit()
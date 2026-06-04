import pytest
from selenium import webdriver
def pytest_addoption(parser):
    parser.addoption("--browser",
                     action="store",
                     default="chrome",
                     help="browser name")
    
@pytest.fixture
def setup(request):
    browser=request.config.getoption("--browser")
    if browser == "chrome":
     driver=webdriver.Chrome()
    elif browser == "Edge":
       driver=webdriver.chrome()
    else:
       raise Exception("browser not supported")
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

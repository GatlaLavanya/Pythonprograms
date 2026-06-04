import pytest
from selenium import webdriver
from datetime import datetime
@pytest.fixture
def setup():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome=yield
    report=outcome.get_result()
    if report.when == "call" and report.failed:
        driver.item.funcargs["setup"]
        timestamp=datetime.now().strftime("%Y%M%D_%H%M%S")
        screenshot_name=f"reports/screenshot/failures_{timestamp}.png"
        driver.save_screenshot(screenshot_name)
        print(f"\nScreenshot saved:{screenshot_name}")    
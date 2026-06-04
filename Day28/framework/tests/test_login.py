import pytest
import time
@pytest.mark.smoke
def test_login(setup):
    driver= setup
    driver.get("https://www.saucedemo.com/")
    time.sleep(10)
    assert "Swag Labs" in driver.title
import pytest
import time
@pytest.mark.smoke
def test_cart(setup):
    driver= setup
    driver.get("https://www.saucedemo.com/")
    time.sleep(10)
    assert "saucedemo" in driver.current_url
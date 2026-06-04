import pytest
@pytest.mark.smoke
def test_google_title(setup):
    driver=setup
    driver.get("https://www.google.com/")
    assert "Google" in driver.title
    print("Google smoke test passed")
    
@pytest.mark.smoke
def test_sauce_title(setup):
    driver=setup
    driver.get("https://www.saucedemo.com/")
    assert "Swag Labs" in driver.title
    print("Swag Labs smoke test passed")
    
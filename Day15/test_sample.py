from selenium import webdriver
def test_google_title():
    driver=webdriver.Chrome()
    driver.get("https://www.google.com/?zx=1779096779969")
    assert "Google"in driver.title
    driver.quit()
def test_addition():
    assert 2 + 3 == 5
    #assert 3 +5 ==9
def test_subraction():
    assert 2-3 == 1

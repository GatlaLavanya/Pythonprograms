from selenium import webdriver
driver=webdriver.Chrome()
driver.get("https://www.w3schools.com/python/")
print(driver.title)
print(driver.current_url)
driver.quit()

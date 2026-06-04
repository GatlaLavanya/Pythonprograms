from selenium import webdriver
import time
driver = webdriver.Chrome()
driver.get("https://www.google.com/")
print("page Title:",driver.title)

print(driver.current_url)
time.sleep(10)
driver.quit()
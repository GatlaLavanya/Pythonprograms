#implicit wait,explicit wait
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://saucedemo.com/")
driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")
waits=WebDriverWait(driver,10)
login_btn=waits.until(EC.element_to_be_clickable((By.ID,"login-button"))
                     )
login_btn.click()
print(driver.title)
print(driver.current_url)
title=driver.find_element("class name","title").text
print("page text:",title)
driver.quit()

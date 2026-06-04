#id,name,xpath,css
from selenium import webdriver
import time
driver=webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
#driver.find_element("id","user-name").send_keys("standard_user")
#driver.find_element("name","password").send_keys("secret_sauce")
#driver.find_element("id","login-button").click()
driver.find_element("xpath","//*[@id='user-name']").send_keys("standard_user")
driver.find_element("css selector","#password").send_keys("secret_sauce")
driver.find_element("id","login-button").click()
print("Current URL:",driver.current_url)
title=driver.find_element("class name","title").text
print("page Text:",title)
time.sleep(10)
driver.quit()
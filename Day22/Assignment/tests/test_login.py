import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
logging.basicConfig(filename="logs/test.log",level=logging.INFO,format="%(asctime)s-%(levelname)s-%(message)s")
driver=None
try:
    logging.info("launching chrome browser")
    driver=webdriver.Chrome()
    driver.maximize_window()
    logging.info("sauce demo website opening")
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.Id,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("secret_sauce")
    driver.find_element(By.ID,"login-button").click()
    if "inventory" in driver.current_url:
        logging.info("Login successful")
        print("login successful")
    else:
        logging.error("login failed")
    time.sleep(3)
except NoSuchElementException as e:
    logging.error(f"Element not found: {e}")
    print("element not found")
except Exception as e:
    logging.error(f"Error occured:{e}")
    print("some error occurred")
finally:
    if driver:
     logging.info("closing browser")
     driver.quit()
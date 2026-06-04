from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()
if "inventory" in driver.current_url:
    print("Login successful")
else:
    print("Login failed")
print("page title:",driver.title)   
driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.ID,"add-to-cart-sauce-labs-bike-light").click()
driver.find_element(By.ID,"add-to-cart-sauce-labs-bolt-t-shirt").click()
driver.find_element(By.CLASS_NAME,"shopping_cart_link").click()
time.sleep(10)
products_names=[]
products=driver.find_elements(By.CLASS_NAME,"inventory_item_name")
for product in products:
 products_names.append(product.text)
 print("products list:",products_names)
 print("product in cart:",product.text)
driver.find_element(By.XPATH,"//*[@id='remove-sauce-labs-backpack']").click()
time.sleep(5)
driver.find_element(By.CLASS_NAME,"bm-burger-button").click()
wait=WebDriverWait(driver,10)
logout = wait.until(EC.element_to_be_clickable((By.XPATH,"//*[@id='logout_sidebar_link']")))
logout.click()
print("logout successful")
time.sleep(10)
driver.quit()    



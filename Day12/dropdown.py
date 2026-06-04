from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://demo.automationtesting.in/Register.html")
#dropdown
select_el=driver.find_element(By.ID,"countrySelect")
select=Select(select_el)
select.select_by_visible_text("India")
assert select.first_selected_option.text == "India"
#alert
driver.execute_script("alert('this is a test script')")
wait=WebDriverWait(driver,10)
alert= wait.until(EC.alert_is_present())
alert.accept()
#checkbox
checkbox=driver.find_element(By.XPATH,"//*[@id='checkbox2']")
checkbox.click()
#radiobutton
radiobutton=driver.findelement(By.XPATH,"//*[@id='basicBootstrapForm']/div[5]/div/label[2]/input")
radiobutton.click()
#validate selection
assert checkbox.is_selected(),"checkbox not checked!"
assert radiobutton.is_selected(),"radiobutton is not selected!"
assert select.first_selected_option.text=="India"
print("All validation passed")
time.sleep(10)
driver.quit()

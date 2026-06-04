from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Proper driver setup ✅
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()
driver.get("https://demo.automationtesting.in/Register.html")

wait = WebDriverWait(driver, 10)

# ✅ dropdown (with wait)
select_el = wait.until(EC.presence_of_element_located((By.ID, "country")))
select = Select(select_el)
select.select_by_visible_text("India")


assert select.first_selected_option.text == "India"
time.sleep(10)

# ✅ alert
driver.execute_script("alert('this is a test script')")
alert = wait.until(EC.alert_is_present())
alert.accept()
time.sleep(10)

# ✅ checkbox
checkbox = wait.until(EC.element_to_be_clickable((By.ID, "checkbox2")))
checkbox.click()
time.sleep(5)
# ✅ radio button
radiobutton = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//*[@id='basicBootstrapForm']/div[5]/div/label[2]/input")
))
radiobutton.click()
time.sleep(5)

# ✅ validation
assert checkbox.is_selected(), "checkbox not checked!"
assert radiobutton.is_selected(),"radiobutton is not selected!"
assert select.first_selected_option.text=="India"
time.sleep(5)
print("All validation passed")
driver.quit()
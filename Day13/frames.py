from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# Open frames page
driver.get("https://the-internet.herokuapp.com/frames")

wait = WebDriverWait(driver, 10)

#  Step 1: Click on "iFrame"
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "iFrame"))).click()

#  Step 2: Wait and switch to iframe
wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "mce_0_ifr")))

#  Step 3: Get text inside editor
text = wait.until(EC.presence_of_element_located((By.ID, "tinymce"))).text

print(text)

#  Step 4: Switch back to main page
driver.switch_to.default_content()

time.sleep(5)
driver.quit()


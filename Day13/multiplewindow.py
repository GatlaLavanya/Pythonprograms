from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# Open website
driver.get("https://the-internet.herokuapp.com/windows")

wait = WebDriverWait(driver, 10)

# Store parent window
parent_window = driver.current_window_handle

# Click link
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Click Here"))).click()

# Wait for new window to open
wait.until(lambda d: len(d.window_handles) > 1)

# Switch to new window safely
for window in driver.window_handles:
    if window != parent_window:
        driver.switch_to.window(window)
        break

# Print title
print(driver.title)

# Wait to observe
import time
time.sleep(5)

driver.quit()

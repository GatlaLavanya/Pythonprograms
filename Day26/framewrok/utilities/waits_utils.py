#create utility class
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class waitUtils:
    def __init__(self,driver):
        self.driver=driver
    def wait_for_element(self,locator,timeout=10):
        return WebDriverWait(self.driver,timeout).until(EC.visibility_of_element_located(locator))
    def wait_and_click(self,locator,timeout=10):
        element=WebDriverWait(self.driver,timeout).until(EC.element_to_be_clickable(locator))
        element.click()
    def wait_and_sendkeys(self,locator,text,timeout=10):
        element=WebDriverWait(self.driver,timeout).until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
    def wait_and_get_text(self,locator,timeout=10):
        element=WebDriverWait(self.driver,timeout).until(EC.visibility_of_element_located(locator))
        return element.text    
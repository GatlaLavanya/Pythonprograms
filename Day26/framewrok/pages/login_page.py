#integrated waits into login page
from selenium import webdriver
from selenium.webdriver.common.by import By
from utilities.waits_utils import waitUtils
class Loginpage(waitUtils):
    username=(By.ID,"user-name")
    password=(By.ID,"password")
    login_button=(By.ID,"login-button")
    product_title=(By.CLASS_NAME,"title")
    def __init__(self,driver):
     super().__init__(driver)
    def login(self,user,pwd):
       self.wait_and_sendkeys(self.username,user)
       self.wait_and_sendkeys(self.password,pwd)
       self.wait_and_click(self.login_button)
    def get_title_product(self):
       return   self.wait_and_get_text(self.product_title)
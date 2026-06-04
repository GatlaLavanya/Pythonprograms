from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class LoginPage(BasePage):
    username=(By.ID,"user-name")
    password=(By.ID,"password")
    login_btn=(By.ID,"login-button")
    def open(self):
        self.driver.get("https://www.saucedemo.com/")

        
    def enter_username(self,username):
        self.driver.find_element(*self.username).send_keys(username)
    def enter_password(self,password):
        self.driver.find_element(*self.password).send_keys(password)
    def click_login(self):
        self.driver.find_element(*self.login_btn).click()
    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
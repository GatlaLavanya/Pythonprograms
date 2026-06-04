import pytest
from selenium import webdriver
from Pages.basepage import BasePage
from selenium.webdriver.common.by import By
class LoginPage(BasePage):
    username=(By.ID,"user-name")
    password=(By.ID,"password")
    login_button=(By.ID,"login-button")
    product_title=(By.CLASS_NAME,"title")
    def __init__(self,driver):
        super().__init__(driver)
    def login(self,username,password):
        self.enter_text(self.username,username)
        self.enter_text(self.password,password)
        self.click(self.login_button)
    def get_products_title(self):
        return self.get_text(self.product_title)
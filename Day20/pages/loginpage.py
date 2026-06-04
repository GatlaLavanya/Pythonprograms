import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
class LoginPage:
    username=(By.ID,"user-name")
    password=(By.ID,"password")
    login_button=(By.ID,"login-button")
    def __init__(self,driver):
        self.driver = driver
    def login(self,username,password):
        self.driver.find_element(*self.username).send_keys("standard_users")
        self.driver.find_element(*self.password).send_keys("secret_sauce")
        self.driver.find_element(*self.login_button).click()
from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage:
    username = (By.ID, "username")
    password = (By.ID, "password")
    login_button = (By.ID, "login-button")
    product_title = (By.CLASS_NAME, "title")

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def get_product_title(self):
        return self.driver.find_element(*self.product_title).text
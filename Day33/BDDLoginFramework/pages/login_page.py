from selenium.webdriver.common.by import By
class LoginPage:
    username=(By.ID,"user-name")
    password=(By.ID,"password")
    login_btn=(By.ID,"login-button")
    def __init__(self,driver):
        self.driver=driver
    def enter_username(self,user):
        self.driver.find_element(*self.username).send_keys(user)
    def enter_password(self,password):
        self.driver.find_element(*self.password).send_keys(password)
    def click_login(self):
        self.driver.findelement(*self.login_btn).click()
        
        
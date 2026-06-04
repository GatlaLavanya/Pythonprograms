class BasePage:
    def __init__(self,driver):
        self.driver =driver
    def get_title(self):
        self.driver.title
    def close_browser(self):
        self.driver.quit()
class productspage:
    def __init__(self,driver):
        self.driver=driver
    def verify_products_page(self):
        return "inventory" in self.driver.current_url
    
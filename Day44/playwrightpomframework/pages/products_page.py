class ProductPage:
    def __init__(self,page):
        self.page=page
        self.products_title=".title"
    def get_products_text(self):
     self.page.locator(self.products_title).text_content()

        
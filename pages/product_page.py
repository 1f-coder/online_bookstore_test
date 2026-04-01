from pages.base_page import BasePage
from config.settings import Locators
import time

class ProductPage(BasePage):
    def get_product_list(self):
        return self.find_elements(Locators.PRODUCTS)
    
    def select_product(self, index=0):
        products = self.get_product_list()
        if products:
            products[index].click()
            return True
        return False
    
    def add_to_cart(self):
        self.click(Locators.ADD_TO_CART)
        time.sleep(1)
        self.accept_alert()
        
    def go_to_cart(self):
        self.click(Locators.CART_LINK)

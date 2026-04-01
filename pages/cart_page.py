from pages.base_page import BasePage
from config.settings import Locators
from faker import Faker
import time

fake = Faker()

class CartPage(BasePage):
    def get_cart_items(self):
        return self.find_elements(Locators.CART_ITEMS)
    
    def get_cart_item_count(self):
        return len(self.get_cart_items())
    
    def click_place_order(self):
        self.click(Locators.PLACE_ORDER_BTN)
        
    def fill_order_form(self, name=None, country=None, city=None, 
                        card=None, month=None, year=None):
        self.send_keys(Locators.NAME_INPUT, name or fake.name())
        self.send_keys(Locators.COUNTRY_INPUT, country or fake.country())
        self.send_keys(Locators.CITY_INPUT, city or fake.city())
        self.send_keys(Locators.CARD_INPUT, card or fake.credit_card_number())
        self.send_keys(Locators.MONTH_INPUT, month or fake.month())
        self.send_keys(Locators.YEAR_INPUT, year or fake.year())
        
    def click_purchase(self):
        self.click(Locators.PURCHASE_BTN)
        
    def is_purchase_successful(self):
        return self.is_displayed(Locators.SUCCESS_MSG)
    
    def complete_purchase(self):
        self.click_place_order()
        time.sleep(1)
        self.fill_order_form()
        self.click_purchase()
        time.sleep(1)
        return self.is_purchase_successful()

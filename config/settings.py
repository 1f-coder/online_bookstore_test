import os
from selenium.webdriver.common.by import By

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class Config:
    BASE_URL = "https://www.demoblaze.com"
    API_BASE_URL = "https://api.demoblaze.com"
    
    DB_HOST = "localhost"
    DB_PORT = 3306
    DB_USER = "root"
    DB_PASSWORD = "123456"
    DB_NAME = "bookstore"
    
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    
    SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")
    REPORT_DIR = os.path.join(BASE_DIR, "reports")
    
    TEST_DATA_DIR = os.path.join(BASE_DIR, "test_data")
    LOG_DIR = os.path.join(BASE_DIR, "logs")

class Locators:
    LOGIN_LINK = (By.ID, "login2")
    USERNAME_INPUT = (By.ID, "loginusername")
    PASSWORD_INPUT = (By.ID, "loginpassword")
    LOGIN_BTN = (By.XPATH, "//button[text()='Log in']")
    WELCOME_USER = (By.ID, "nameofuser")
    
    PRODUCTS = (By.CLASS_NAME, "card-title")
    ADD_TO_CART = (By.XPATH, "//a[text()='Add to cart']")
    CART_LINK = (By.ID, "cartur")
    CART_ITEMS = (By.XPATH, "//tbody/tr")
    PLACE_ORDER_BTN = (By.XPATH, "//button[text()='Place Order']")
    
    NAME_INPUT = (By.ID, "name")
    COUNTRY_INPUT = (By.ID, "country")
    CITY_INPUT = (By.ID, "city")
    CARD_INPUT = (By.ID, "card")
    MONTH_INPUT = (By.ID, "month")
    YEAR_INPUT = (By.ID, "year")
    PURCHASE_BTN = (By.XPATH, "//button[text()='Purchase']")
    SUCCESS_MSG = (By.XPATH, "//h2[contains(text(), 'Thank you')]")

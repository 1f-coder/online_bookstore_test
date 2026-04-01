from pages.base_page import BasePage
from config.settings import Config, Locators

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get(Config.BASE_URL)
        
    def open_login_modal(self):
        self.click(Locators.LOGIN_LINK)
        
    def enter_username(self, username):
        self.send_keys(Locators.USERNAME_INPUT, username)
        
    def enter_password(self, password):
        self.send_keys(Locators.PASSWORD_INPUT, password)
        
    def click_login_button(self):
        self.click(Locators.LOGIN_BTN)
        
    def login(self, username, password):
        self.open_login_modal()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        
    def is_logged_in(self, username):
        welcome_text = self.get_text(Locators.WELCOME_USER)
        return f"Welcome {username}" in welcome_text

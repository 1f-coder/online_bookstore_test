from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.settings import Config
import os
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
        
    def find_element(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Element not found: {locator}")
    
    def find_elements(self, locator):
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException:
            return []
    
    def click(self, locator):
        element = self.find_element(locator)
        element.click()
    
    def send_keys(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        return self.find_element(locator).text
    
    def is_displayed(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except:
            return False
    
    def take_screenshot(self, name):
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        screenshot_path = os.path.join(Config.SCREENSHOT_DIR, f"{name}_{timestamp}.png")
        os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
        self.driver.save_screenshot(screenshot_path)
        return screenshot_path
    
    def switch_to_alert(self):
        return self.wait.until(EC.alert_is_present())
    
    def accept_alert(self):
        alert = self.switch_to_alert()
        alert.accept()

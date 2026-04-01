import pytest
import allure
from pages.login_page import LoginPage

@allure.feature("登录功能")
class TestLogin:
    
    @allure.story("正常登录")
    @allure.title("测试有效用户登录")
    def test_valid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.login("testuser", "testpass")
        assert login_page.is_logged_in("testuser")
    
    @allure.story("异常登录")
    @allure.title("测试空用户名登录")
    def test_empty_username(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_modal()
        login_page.enter_password("testpass")
        login_page.click_login_button()
        alert = login_page.switch_to_alert()
        assert "Please fill out Username and Password." in alert.text

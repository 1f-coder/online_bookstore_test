import pytest
import allure
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

@allure.feature("购买流程")
class TestPurchase:
    
    @allure.story("完整购买流程")
    @allure.title("测试从浏览商品到完成购买的完整流程")
    def test_complete_purchase_flow(self, driver):
        login_page = LoginPage(driver)
        product_page = ProductPage(driver)
        cart_page = CartPage(driver)
        
        with allure.step("浏览商品"):
            assert product_page.get_product_list()
        
        with allure.step("选择商品"):
            product_page.select_product(0)
        
        with allure.step("添加到购物车"):
            product_page.add_to_cart()
        
        with allure.step("进入购物车"):
            product_page.go_to_cart()
        
        with allure.step("验证购物车有商品"):
            assert cart_page.get_cart_item_count() > 0
        
        with allure.step("完成购买"):
            assert cart_page.complete_purchase()

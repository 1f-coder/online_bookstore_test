import pytest
import allure

@allure.feature("API测试")
class TestAPI:
    
    @allure.story("商品列表接口")
    @allure.title("测试获取商品列表")
    def test_get_products(self, api_helper):
        response = api_helper.post("/entries", json={})
        assert response.status_code == 200
        data = response.json()
        assert "Items" in data
        assert len(data["Items"]) > 0
    
    @allure.story("用户接口")
    @allure.title("测试登录接口")
    def test_login_api(self, api_helper):
        response = api_helper.post("/login", json={
            "username": "testuser",
            "password": "testpass"
        })
        assert response.status_code == 200

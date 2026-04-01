import pytest
import allure

@allure.feature("数据库测试")
class TestDatabase:
    
    @allure.story("数据验证")
    @allure.title("测试库存扣减")
    def test_inventory_deduction(self, db_helper):
        original_stock = db_helper.execute_query(
            "SELECT stock FROM products WHERE id = %s", (1,)
        )
        
        db_helper.execute_update(
            "UPDATE products SET stock = stock - 1 WHERE id = %s", (1,)
        )
        
        new_stock = db_helper.execute_query(
            "SELECT stock FROM products WHERE id = %s", (1,)
        )
        
        assert original_stock[0]["stock"] - 1 == new_stock[0]["stock"]

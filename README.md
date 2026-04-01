# 在线书店自动化测试项目

## 项目概述
这是一个基于 Python + Pytest + Selenium 的 Web 自动化测试项目，包含 UI 自动化、接口测试、数据库测试和性能测试。

## 技术栈
- **测试框架**: pytest
- **UI自动化**: Selenium 4
- **接口测试**: requests
- **数据库**: PyMySQL
- **测试报告**: pytest-html, Allure
- **测试数据**: Faker

## 项目结构
```
online_bookstore_test/
├── config/              # 配置文件
│   └── settings.py      # 配置和定位器
├── pages/               # Page Object Model
│   ├── base_page.py     # 基类
│   ├── login_page.py    # 登录页
│   ├── product_page.py  # 商品页
│   └── cart_page.py     # 购物车页
├── utils/               # 工具类
│   ├── driver_factory.py # 驱动工厂
│   ├── api_helper.py    # API助手
│   └── db_helper.py     # 数据库助手
├── tests/               # 测试用例
│   ├── test_login.py    # 登录测试
│   ├── test_purchase.py # 购买流程测试
│   ├── test_api.py      # API测试
│   └── test_db.py       # 数据库测试
├── conftest.py          # pytest配置
├── requirements.txt     # 依赖包
└── README.md
```

## 核心原理详解

### 1. Page Object Model (POM) 设计模式
**原理**: 将页面元素定位和操作封装在独立的类中，实现测试代码与页面逻辑的分离。

**优势**:
- 提高代码可维护性：页面元素变更只需修改一处
- 提高代码复用性：页面操作可被多个测试用例复用
- 提高可读性：测试用例更接近自然语言描述

**核心实现**:
- `BasePage`: 封装通用的 Selenium 操作（点击、输入、等待等）
- 各页面对象: 继承 BasePage，实现特定页面的业务逻辑

### 2. Fixture 机制
**原理**: pytest 的 fixture 用于提供测试前置条件和后置清理，替代传统的 setup/teardown。

**实现**:
- `driver` fixture: 负责浏览器的启动和关闭
- `api_helper` fixture: 提供 API 测试客户端
- `db_helper` fixture: 提供数据库连接

**优势**:
- 灵活的作用域控制（function、class、module、session）
- 依赖注入机制，便于组合使用
- 自动的资源清理

### 3. 显式等待 vs 隐式等待
**原理**:
- **隐式等待**: 设置全局等待时间，每次查找元素时都等待
- **显式等待**: 针对特定元素设置等待条件，更精确

**最佳实践**:
- 使用显式等待处理动态元素
- 避免混合使用两种等待方式

### 4. Allure 报告集成
**原理**: 通过装饰器标记测试用例，生成美观的测试报告。

**使用方式**:
- `@allure.feature`: 定义功能模块
- `@allure.story`: 定义用户故事
- `@allure.step`: 定义测试步骤

## 运行测试

```bash
# 安装依赖
pip install -r requirements.txt

# 运行所有测试
pytest tests/ -v

# 生成 HTML 报告
pytest tests/ --html=reports/report.html

# 生成 Allure 报告
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

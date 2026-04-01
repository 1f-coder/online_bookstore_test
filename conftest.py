import pytest
from utils.driver_factory import DriverFactory
from config.settings import Config
import os

def pytest_configure(config):
    os.makedirs(Config.REPORT_DIR, exist_ok=True)
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
    os.makedirs(Config.LOG_DIR, exist_ok=True)

@pytest.fixture(scope="function")
def driver():
    driver = DriverFactory.get_driver(browser="chrome", headless=False)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def api_helper():
    from utils.api_helper import APIHelper
    return APIHelper()

@pytest.fixture(scope="function")
def db_helper():
    from utils.db_helper import DBHelper
    return DBHelper()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_name = f"failed_{item.name}"
            from pages.base_page import BasePage
            page = BasePage(driver)
            page.take_screenshot(screenshot_name)

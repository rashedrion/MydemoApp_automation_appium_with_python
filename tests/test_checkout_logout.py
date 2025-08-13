import json
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.menu_page import MenuPage

@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.set_capability("platformName", "Android")
    options.set_capability("deviceName", "emulator-5554")
    options.set_capability("automationName", "UiAutomator2")
    options.set_capability("app", "./app/MyDemoApp.apk")
    driver = webdriver.Remote("http://localhost:4723", options=options)
    yield driver
    driver.quit()

def test_checkout_logout(driver):
    with open("./data/test_data.json") as f:
        data = json.load(f)

    LoginPage(driver).login(data["username"], data["password"])
    catalog = CatalogPage(driver)
    catalog.add_product("Sauce Labs Bike Light", qty=3)
    catalog.go_to_cart()
    cart = CartPage(driver)
    cart.remove_product("Sauce Labs Bolt T-Shirt")
    checkout = CheckoutPage(driver)
    checkout.fill_shipping(data["shipping"])
    checkout.fill_payment(data["payment"])
    checkout.place_order()
    MenuPage(driver).logout()

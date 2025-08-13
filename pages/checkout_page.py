from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage

class CheckoutPage(BasePage):
    def fill_shipping(self, shipping_data):
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Full Name* input field", shipping_data["full_name"])
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Address Line 1* input field", shipping_data["address"])
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "City* input field", shipping_data["city"])
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Zip Code* input field", shipping_data["zip"])
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Country* input field", shipping_data["country"])
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("To Payment")')

    def fill_payment(self, payment_data):
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Card Number* input field", payment_data["card_number"])
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Expiration Date* input field", payment_data["expiry"])
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Security Code* input field", payment_data["cvv"])
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Review Order")')

    def place_order(self):
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Place Order")')

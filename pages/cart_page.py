from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage

class CartPage(BasePage):
    def remove_product(self, product_name):
        self.scroll_to_text(product_name, AppiumBy)
        self.wait_and_click(
            AppiumBy.XPATH,
            f'//android.view.ViewGroup[.//android.widget.TextView[@text="{product_name}"]]//android.widget.TextView[@text="Remove Item"]'
        )

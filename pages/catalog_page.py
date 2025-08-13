from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage

class CatalogPage(BasePage):
    def add_product(self, product_name, qty=1):
        self.scroll_to_text(product_name, AppiumBy)
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{product_name}")')
        for _ in range(qty - 1):
            self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().description("counter plus button")')
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Add To Cart")')

    def go_to_cart(self):
        self.wait_and_click(AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="cart badge"]/android.widget.ImageView')

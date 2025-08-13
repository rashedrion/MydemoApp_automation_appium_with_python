from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage

class LoginPage(BasePage):
    def login(self, username, password):
        self.wait_and_click(AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="open menu"]/android.widget.ImageView')
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Log In")')
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Username input field", username)
        self.wait_and_send(AppiumBy.ACCESSIBILITY_ID, "Password input field", password)
        self.wait_and_click(AppiumBy.ACCESSIBILITY_ID, "Login button")

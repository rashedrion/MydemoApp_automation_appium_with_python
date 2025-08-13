from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class MenuPage(BasePage):
    def logout(self):
        self.wait_and_click(AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="open menu"]/android.widget.ImageView')
        self.wait_and_click(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Log Out")')
        self.wait_and_click(AppiumBy.ID, "android:id/button1")
        self.wait.until(
            EC.text_to_be_present_in_element((AppiumBy.ID, "android:id/alertTitle"), "You are successfully logged out.")
        )
        self.wait_and_click(AppiumBy.ID, "android:id/button1")

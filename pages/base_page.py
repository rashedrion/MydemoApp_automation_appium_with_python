from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def wait_and_click(self, by, value):
        el = self.wait.until(EC.element_to_be_clickable((by, value)))
        el.click()
        return el

    def wait_and_send(self, by, value, text):
        el = self.wait.until(EC.presence_of_element_located((by, value)))
        el.clear()
        el.send_keys(text)
        return el

    def wait_for_text(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def scroll_to_text(self, text, AppiumBy):
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("{text}"))'
        )

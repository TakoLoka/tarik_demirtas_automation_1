import time
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

# Private Base Page Class which is used as a base to perform operations on all other pages

class _BasePage:
    """Shared utilities for Page Objects."""

    def __init__(self, driver, wait_timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self, url: str):
        self.driver.get(url)
        return self

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait_visible(locator)
        if self.driver.capabilities.get("browserName", "").lower().__contains__("chrome"):
            ActionChains(self.driver).move_to_element(element).perform()
        elif self.driver.capabilities.get("browserName", "").lower().__contains__("firefox"):
            # Firefox Scroll Fix
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    def type(self, locator, text: str, clear_first=True):
        el = self.wait_visible(locator)
        if clear_first:
            el.clear()
        el.send_keys(text)
        return self

    def get_text(self, locator) -> str:
        return self.wait_visible(locator).text
    
    def hover(self, locator):
        element = self.wait_visible(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        return self
    
    def get_url(self) -> str:
        return self.driver.current_url
    
    def is_visible(self, locator, timeout: int = None) -> bool:
        try:
            wait_time = timeout or self.wait._timeout
            WebDriverWait(self.driver, wait_time).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def get_count(self, locator) -> int:
        elements = self.driver.find_elements(*locator)
        return len(elements)
    
    def get_new_tab_url(self, switch: bool = True) -> str:
        time.sleep(3)
        handles = self.driver.window_handles
        if len(handles) < 2:
            raise RuntimeError("No new tab found")

        new_tab = handles[-1]  # last opened tab
        if switch:
            self.driver.switch_to.window(new_tab)
        return self.driver.current_url
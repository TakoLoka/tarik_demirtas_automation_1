import time
from selenium.webdriver.common.by import By
from ._internal.base_page import _BasePage

class OpenPositionsPage(_BasePage):
    SELECT_LOCATION_CONTAINER = (By.ID, "select2-filter-by-location-container")
    SELECT_DEPARTMENT_CONTAINER = (By.ID, "select2-filter-by-department-container")
    POSITION_LIST_ITEMS = (By.CSS_SELECTOR, "#career-position-list .position-list-item")
    COOKIES_BAR_REJECT_BTN = (By.CSS_SELECTOR, "#wt-cli-reject-btn")
    VIEW_ROLE_BUTTON = (By.XPATH, "//*[@id='jobs-list']/div/div/a[.='View Role']")
    RESPONSE_COUNT_LOCATOR = (By.ID, "deneme")

    def filter_by_location_item(self, location: str):
        return (By.XPATH, f"//*[@id='select2-filter-by-location-results']/li[.='{location}']")
    
    def filter_by_department_item(self, department: str):
        return (By.XPATH, f"//*[@id='select2-filter-by-department-results']/li[.='{department}']")
    
    def position_container(self, index: int):
        return (By.CSS_SELECTOR, f"#career-position-list .position-list-item:nth-of-type({index + 1})")
    
    def position_list_item_location(self, index: int):
        return (By.CSS_SELECTOR, f"#career-position-list .position-list-item:nth-of-type({index + 1}) .position-location")
    
    def position_list_item_department(self, index: int):
        return (By.CSS_SELECTOR, f"#career-position-list .position-list-item:nth-of-type({index + 1}) .position-department")
    
    def position_list_item_title(self, index: int):
        return (By.CSS_SELECTOR, f"#career-position-list .position-list-item:nth-of-type({index + 1}) .position-title")
    
    
    def reject_cookies(self):
        return self.click(self.COOKIES_BAR_REJECT_BTN)
    
    def select_filter_by_location(self, location: str):
        self.click(self.SELECT_LOCATION_CONTAINER)
        FILTER_BY_LOCATION_RESULTS = self.filter_by_location_item(location)
        return self.click(FILTER_BY_LOCATION_RESULTS)
    
    def select_filter_by_department(self, department: str):
        self.click(self.SELECT_DEPARTMENT_CONTAINER)
        FILTER_BY_DEPARTMENT_RESULTS = self.filter_by_department_item(department)
        return self.click(FILTER_BY_DEPARTMENT_RESULTS)
    
    def career_list_count(self):
        return self.get_count(self.POSITION_LIST_ITEMS)
    
    def position_list_item_location(self, index) -> str:
        location_text_selector = self.position_list_item_location(index)
        return self.get_text(location_text_selector)
    
    def position_list_item_department(self, index) -> str:
        department_text_selector = self.position_list_item_department(index)
        return self.get_text(department_text_selector)
    
    def position_list_item_title(self, index) -> str:
        department_text_selector = self.position_list_item_title(index)
        return self.get_text(department_text_selector)
    
    def click_view_role_button(self, index):
        position_container = self.position_container(index)
        self.hover(position_container)
        return self.click(self.VIEW_ROLE_BUTTON)
    
    def get_position_count(self):
        return int(self.wait_visible(self.RESPONSE_COUNT_LOCATOR).text)
    
    def wait_for_positions_change(self, previous_count: int, polling_duration: int, max_retries: int = 5):
        time.sleep(polling_duration)
        current_count = int(self.get_position_count())
        retry_count = 0
        while previous_count == current_count and retry_count < max_retries:
            time.sleep(polling_duration)
            current_count = int(self.get_position_count())
            retry_count = retry_count + 1
            
        return current_count
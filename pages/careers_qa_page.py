from selenium.webdriver.common.by import By
from ._internal.base_page import _BasePage

class CareersQAPage(_BasePage):
    SEE_ALL_JOBS = (By.CSS_SELECTOR, "#page-head a.btn")
    
    def click_see_all_jobs(self):
        return self.click(self.SEE_ALL_JOBS)
    
    
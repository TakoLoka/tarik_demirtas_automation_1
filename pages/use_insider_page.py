from selenium.webdriver.common.by import By
from ._internal.base_page import _BasePage

class UseInsiderPage(_BasePage):
    NAVBAR_COMPANY = (By.CSS_SELECTOR, ".nav-item.dropdown:nth-of-type(6)")
    NAVBAR_COMPANY_CAREERS = (By.CSS_SELECTOR, ".new-menu-dropdown-layout-6-mid-container > .dropdown-sub:nth-of-type(2)")
    
    def hover_navbar_company(self):
        return self.hover(self.NAVBAR_COMPANY)
    
    def click_company_careers(self):
        return self.click(self.NAVBAR_COMPANY_CAREERS)
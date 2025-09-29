from selenium.webdriver.common.by import By
from ._internal.base_page import _BasePage

class CareersPage(_BasePage):
    LOCATIONS = (By.ID, "career-our-location")
    TEAMS = (By.ID, "career-find-our-calling")
    LIFE_AT_INSIDER = (By.CSS_SELECTOR, "section.elementor-section")
    
    def is_locations_visible(self):
        return self.is_visible(self.LOCATIONS)
    
    def is_teams_visible(self):
        return self.is_visible(self.TEAMS)
    
    def is_life_at_insider_visible(self):
        return self.is_visible(self.LIFE_AT_INSIDER)
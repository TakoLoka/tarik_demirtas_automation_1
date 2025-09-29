import time
from pages.use_insider_page import UseInsiderPage
from pages.careers_page import CareersPage
from pages.careers_qa_page import CareersQAPage
from pages.open_positions_page import OpenPositionsPage

GLOBAL_WAIT_TIMEOUT_SECONDS = 2

# Q1: Visit https://useinsider.com/ and check Insider home page is opened or not
def test_useinsider(driver, config):
    # Definitions
    use_insider_page = UseInsiderPage(driver)
    
    # Operations
    go_to_insider = use_insider_page.open(config.BASE_URL)
    
    # Assertions
    assert go_to_insider

# Q2: Select the “Company” menu in the navigation bar, select “Careers” and check Career
# page, its Locations, Teams, and Life at Insider blocks are open or not
def test_careers(driver, config):
    # Definitions
    use_insider_page = UseInsiderPage(driver)
    careers_page = CareersPage(driver)
    
    # Operations
    use_insider_page.open(config.BASE_URL)
    use_insider_page.hover_navbar_company()
    use_insider_page.click_company_careers()
    
    # Assertions
    current_url = use_insider_page.get_url()
    is_locations_visible = careers_page.is_locations_visible()
    is_teams_visible = careers_page.is_teams_visible()
    is_life_at_insider_visible = careers_page.is_locations_visible()
    
    assert current_url.__contains__("/careers")
    assert is_locations_visible
    assert is_teams_visible
    assert is_life_at_insider_visible

# Q3: Go to https://useinsider.com/careers/quality-assurance/, click “See all QA jobs”, filter
# jobs by Location: “Istanbul, Turkey”, and Department: “Quality Assurance”, check the
# presence of the job list
def test_careers_qa_istanbul(driver, config):
    # Definitions
    careers_qa_page = CareersQAPage(driver)
    open_positions_page = OpenPositionsPage(driver)
    
    # Operations
    careers_qa_page.open(config.BASE_URL + "/careers/quality-assurance")
    careers_qa_page.click_see_all_jobs()
    # Reject cookies to avoid unwanted interruptions and Google is migrating from cookies soon.
    open_positions_page.reject_cookies()
    
    # IMPORTANT: Here is something to mention "Istanbul, Turkiye" replaces "Istanbul, Turkey" in the question 
    # I went with it since this seems right on the validation perspective
    
    # IMPORTANT: There is a bug in this page where the results from API comes later than the container itself.
    # Comment the wait below and run to see the behavior.
    current_position_count = open_positions_page.get_position_count()
    open_positions_page.select_filter_by_location("Istanbul, Turkiye")
    current_position_count = open_positions_page.wait_for_positions_change(current_position_count, GLOBAL_WAIT_TIMEOUT_SECONDS)
    open_positions_page.select_filter_by_department("Quality Assurance")
    current_position_count = open_positions_page.wait_for_positions_change(current_position_count, GLOBAL_WAIT_TIMEOUT_SECONDS)
    
    # Assertions
    list_istanbul_count = open_positions_page.career_list_count()
    assert list_istanbul_count > 0
    
def test_open_positions_filters(driver, config):
    # Definitions
    careers_qa_page = CareersQAPage(driver)
    open_positions_page = OpenPositionsPage(driver)
    
    # Operations
    careers_qa_page.open(config.BASE_URL + "/careers/quality-assurance")
    careers_qa_page.click_see_all_jobs()
    # Reject cookies to avoid unwanted interruptions and Google is migrating from cookies soon.
    open_positions_page.reject_cookies()
    
    current_position_count = open_positions_page.get_position_count()
    open_positions_page.select_filter_by_location("Istanbul, Turkiye")
    current_position_count = open_positions_page.wait_for_positions_change(current_position_count, GLOBAL_WAIT_TIMEOUT_SECONDS)
    open_positions_page.select_filter_by_department("Quality Assurance")
    current_position_count = open_positions_page.wait_for_positions_change(current_position_count, GLOBAL_WAIT_TIMEOUT_SECONDS)
    
    list_istanbul_count = open_positions_page.career_list_count()
    
    # Q4: Check that all jobs’ Position contains “Quality Assurance”, Department contains
    # “Quality Assurance”, and Location contains “Istanbul, Turkey”
    # Assertions
    for i in range(0, list_istanbul_count):
        position_title = open_positions_page.position_list_item_title(i)
        location = open_positions_page.position_list_item_location(i)
        department = open_positions_page.position_list_item_department(i)
        assert position_title.__contains__("Quality Assurance")
        assert department.__contains__("Quality Assurance")
        assert location.__contains__("Istanbul, Turkiye")

def test_view_role_button(driver, config):
    # Definitions
    careers_qa_page = CareersQAPage(driver)
    open_positions_page = OpenPositionsPage(driver)
    # Operations
    careers_qa_page.open(config.BASE_URL + "/careers/quality-assurance")
    careers_qa_page.click_see_all_jobs()
    # Reject cookies to avoid unwanted interruptions and Google is migrating from cookies soon.
    open_positions_page.reject_cookies()
    
    current_position_count = open_positions_page.get_position_count()
    open_positions_page.select_filter_by_location("Istanbul, Turkiye")
    current_position_count = open_positions_page.wait_for_positions_change(current_position_count, GLOBAL_WAIT_TIMEOUT_SECONDS)
    open_positions_page.select_filter_by_department("Quality Assurance")
    current_position_count = open_positions_page.wait_for_positions_change(current_position_count, GLOBAL_WAIT_TIMEOUT_SECONDS)
    
    open_positions_page.click_view_role_button(0)
    view_role_url = open_positions_page.get_new_tab_url()
    assert view_role_url.__contains__(config.JOBS_LEVER_URL)
    
    
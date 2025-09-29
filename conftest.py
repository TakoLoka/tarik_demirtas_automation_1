import os
import pathlib
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from utils.config import Config

def _ensure_dir(path: str):
    pathlib.Path(path).mkdir(parents=True, exist_ok=True)

def _build_driver(browser: str, headless: bool, maximize: bool):
    # Init driver with options
    driver = None
    
    if browser == "chrome":
        opts = ChromeOptions()
        if headless:
            opts.add_argument("--headless=new")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=opts
        )

    elif browser == "firefox":
        opts = FirefoxOptions()
        if headless:
            opts.add_argument("-headless")

        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=opts
        )

        # Firefox ignores maximize in headless. Handle both cases:
        if maximize and not headless:
            driver.maximize_window()
        else:
            # give a sensible default size (esp. in headless)
            driver.set_window_size(1366, 900)

    else:
        raise ValueError(f"Unsupported browser: {browser}")
    
    if maximize:
        driver.maximize_window()
        
    return driver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", help="chrome or firefox")
    parser.addoption("--headed", action="store_true", help="Run in headed mode (overrides HEADLESS)")

@pytest.fixture(scope="session")
def config(pytestconfig):
    # Allow CLI to override .env defaults
    if pytestconfig.getoption("--browser"):
        Config.BROWSER = pytestconfig.getoption("--browser").lower()
    if pytestconfig.getoption("--headed"):
        Config.HEADLESS = False
    _ensure_dir(Config.SCREENSHOTS_DIR)
    return Config

@pytest.fixture(scope="function")
def driver(request, config):
    drv = _build_driver(config.BROWSER, config.HEADLESS, config.MAXIMIZE)
    # Attach to test node so hooks can access for screenshots
    request.node._driver = drv
    yield drv
    drv.quit()

def _screenshot(item, when: str, report):
    """Take a screenshot if the test failed at any phase (setup/call/teardown)."""
    drv = getattr(item, "_driver", None)
    if not drv:
        return
    if report.failed:
        # filename: <testname>__<phase>.png
        name = f"{item.name}__{when}.png"
        path = os.path.join(Config.SCREENSHOTS_DIR, name)
        try:
            drv.save_screenshot(path)
        except Exception:
            pass  # Avoid masking original failure

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # Let pytest create the report first
    outcome = yield
    rep = outcome.get_result()
    if rep.when in ("setup", "call", "teardown") and rep.failed:
        _screenshot(item, rep.when, rep)
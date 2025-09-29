import os
from dotenv import load_dotenv

load_dotenv()

# Read string environment boolean values as bool values in Python
def to_py_bool(v, default=False):
    if v is None:
        return default
    return str(v).strip().lower() in {"1", "true", "yes", "on"}

class Config:
    # Set .env variables and defaults for these variables
    BASE_URL = os.getenv("BASE_URL", "https://useinsider.com/")
    JOBS_LEVER_URL = os.getenv("JOBS_LEVER_URL", "https://jobs.lever.co/")
    BROWSER = os.getenv("BROWSER", "chrome").lower()
    HEADLESS = to_py_bool(os.getenv("HEADLESS", "true"))
    MAXIMIZE = to_py_bool(os.getenv("MAXIMIZE", "true"))
    SCREENSHOTS_DIR = os.getenv("SCREENSHOTS_DIR", "screenshots")
    PAGELOAD_TIMEOUT = int(os.getenv("PAGELOAD_TIMEOUT", "30"))
    WAIT_TIMEOUT = int(os.getenv("WAIT_TIMEOUT", "10"))
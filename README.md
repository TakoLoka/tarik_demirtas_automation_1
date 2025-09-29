# Insider - Selenium Task 3 - Tarık Emre Demirtaş

## How to Install & Run

## 1. Clone and Enter the Project

Use the following bash command(s):

```bash
git clone <my-repo-url> <your-directory-path>
cd <your-directory-path>
```

## 2. Install Dependencies

Use the following bash command(s):

```bash
pip install -r requirements.txt
```

## 3. Configuring Tests

There are 2 ways to configure tests:

- Use the .env file inside the project to inspect/edit any of the test parameters as you please.
- Use ```pytest -q --browser=firefox``` or similar settings as parameters in bash commands in order to override the .env values as you please.

## 4. Running Tests

As mentioned in the previous section I've utilized pytest as a test framework to work with Selenium + Python throughout the task. Therefore, all the methods mentioned in PyTest documentation found in: <https://docs.pytest.org/en/stable/how-to/usage.html> apply to this project.

**Example:**

```pytest -q --browser=firefox --headless=false```

## 5. Project Structure (Important)

Base project structure can be observed from the below tree:

```
└── 📁insider_tarik_demirtas
    └── 📁pages
        └── 📁_internal
            ├── __init__.py
            ├── base_page.py
        ├── __init__.py
        ├── careers_page.py
        ├── careers_qa_page.py
        ├── open_positions_page.py
        ├── use_insider_page.py
    └── 📁screenshots
        ├── test_navbar_careers__call.png
    └── 📁tests
        ├── __init__.py
        ├── test_use_insider.py
    └── 📁utils
        ├── __init__.py
        ├── config.py
    ├── .env
    ├── .gitignore
    ├── conftest.py
    ├── README.md
    └── requirements.txt
```

### 5.1 Important Files

#### 5.1.1 "tests/test_insider.py"

All the tasks are put into the same file in order to make the task more visible from a single base. Looking at this test file should direct you to correct page functions.

#### 5.1.2 "pages/_internal/base_page.py"

Most of the heavy duty in the task are completed within ```pages/_internal/base_page.py``` file so taking a look here is crucial for some operations. I've edited some behavior for clicking and waiting elements in this file and derived all my page classes from this base functions.

#### 5.1.3 "conftest.py"

Base configurations for drivers and setting parameters are done in this conftest.py file. Also contains the required screenshot functionality for "setup", "call", "teardown" stages of the test.

#### 5.1.4 ".env"

Contains the parameters required throughout the test. Can be overriden by bash commands.

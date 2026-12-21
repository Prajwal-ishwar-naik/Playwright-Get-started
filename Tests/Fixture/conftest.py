import pytest
from playwright.sync_api import Page, expect
  
@pytest.fixture #idu decorator
def logged_in_page(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
    yield page  # ಲಾಗಿನ್ ಆದ ಪೇಜ್ ಅನ್ನು ನಿಮ್ಮ test ಗೆ ಕೊಡುತ್ತದೆ

    #Here what happens the lines of code above the yeild page which runs first and get the login done and and the real automation will run which is present in diffrent file after that automation done the lines of code below the yeild will runs which could be logout or something

# WHY FIXTURES MATTER (Easy-to-remember notes + commands)

#
# 1. No duplication:
#    Write login, navigation, or test-data setup once in conftest.py,
#    and reuse it in every test that asks for `logged_in_page` (no copy-pasting!).
#
# 2. Built-in cleanup:
#    Anything you write AFTER `yield page` runs automatically when the test ends
#    (even if the test fails!)—great for logging out or deleting dummy test data.
#
# 3. Easy maintenance:
#    If the login page's button or URL or credintials changes tomorrow, you only fix it in THIS
#    one fixture instead of editing 20+ separate test files.
#
# 4. Cleaner tests:
#    Your test functions stay short and focused only on what they are checking
#    (e.g., Dashboard, Leave, Admin), not on how to log in and get there.
#
# 5. Composable:
#    One fixture can depend on another fixture (just like `logged_in_page(page: Page)`
#    uses Playwright's built-in `page` fixture) to build complex setups step by step.
#
# 6. Faster suites:
#    Using scopes like `@pytest.fixture(scope="session")` or `scope="module"` lets
#    you run heavy setup once and share it across many tests instead of repeating it.
#
# --- How to use & run a test with this fixture ---
# In any `test_*.py` file inside `Tests/Fixture/`, no import is needed:
#     def test_dashboard(logged_in_page):
#         expect(logged_in_page.get_by_role("heading", name="Dashboard")).to_be_visible()
#
# Run command:
#     ./venv/bin/pytest Tests/Fixture/ -s -W ignore --headed
    print("ALL THE TEST CASES ARE EXECUTED ")
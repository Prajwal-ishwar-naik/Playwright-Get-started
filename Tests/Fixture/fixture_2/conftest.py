# What this file does: Defines a 2nd composable fixture (`admin_page`) in its own conftest.py inside fixture_2/.
# admin_page(): Automatically reuses `logged_in_page` from the parent Tests/Fixture/conftest.py,
# clicks the "Admin" menu link, waits for "System Users", yields the page to the test, and prints cleanup after.

import pytest
from playwright.sync_api import expect


@pytest.fixture
def admin_page(logged_in_page):
    logged_in_page.get_by_role("link", name="Admin").click()
    expect(logged_in_page.get_by_role("heading", name="System Users")).to_be_visible()
    yield logged_in_page
    print("Admin fixture cleanup done")

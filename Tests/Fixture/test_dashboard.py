# What this file does: Tests the OrangeHRM Dashboard using our custom `logged_in_page` fixture from conftest.py.
# test_dashboard(): Receives the already-logged-in page from conftest.py (no login code needed here!)
# and verifies that the "Dashboard" heading is visible.

from playwright.sync_api import Page,expect
def test_dashboard(logged_in_page):
    expect(logged_in_page.get_by_role("heading", name="Dashboard")).to_be_visible()
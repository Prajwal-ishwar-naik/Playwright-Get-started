# What this file does: Tests the OrangeHRM Admin page using the `admin_page` fixture from fixture_2/conftest.py.
# test_admin_page(): Receives the page already logged in AND on the Admin page,
# and verifies that the "System Users" heading is visible.

from playwright.sync_api import expect


def test_admin_page(admin_page):
    expect(admin_page.get_by_role("heading", name="System Users")).to_be_visible()

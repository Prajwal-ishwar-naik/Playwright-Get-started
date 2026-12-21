# What this file does: Reuses the saved login session from state.json so you skip the login screen on OrangeHRM Demo.
# test_login_state_saved_or_not(): Creates a new browser context loaded with state.json (cookies + localStorage),
# opens the Dashboard directly, and verifies the "Dashboard" heading is visible without typing Username/Password.

from playwright.sync_api import Browser, expect


def test_login_state_saved_or_not(browser: Browser):
    # Create a fresh browser context pre-loaded with the saved login session from state.json
    context = browser.new_context(storage_state="state.json")
    page = context.new_page()

    # Open OrangeHRM (already logged in thanks to state.json)
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    expect(page.locator(".oxd-text.oxd-text--h6.oxd-topbar-header-breadcrumb-module")).to_have_text("Dashboard")
    page.wait_for_timeout(10000)

    context.close()

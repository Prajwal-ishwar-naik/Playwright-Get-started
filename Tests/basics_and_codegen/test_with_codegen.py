# What this file does: Standalone Playwright Codegen script (run with `python`, not `pytest`) that automates OrangeHRM Demo.
# run(): Launches Chromium with slow_mo=1000, logs into OrangeHRM, opens and closes the About modal,
# logs out back to the login page, and closes the browser cleanly.

import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False, slow_mo=1000)
    context = browser.new_context()
    page = context.new_page()
    print("1. Opening login page...")
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible(timeout=15000)
    print("2. Logged in -> Dashboard loaded")

    page.locator(".oxd-userdropdown-tab").click()
    expect(page.get_by_role("menuitem", name="About")).to_be_visible()
    page.get_by_role("menuitem", name="About").click()
    print("3. Opened About modal")

    # Wait for the About modal close button to appear, then close it
    expect(page.get_by_role("button", name="×")).to_be_visible()
    page.get_by_role("button", name="×").click()
    print("4. Closed About modal")

    page.locator(".oxd-userdropdown-tab").click()
    expect(page.get_by_role("menuitem", name="Logout")).to_be_visible()
    page.get_by_role("menuitem", name="Logout").click()

    # Wait until logout completes and returns to the login page
    expect(page).to_have_url(re.compile("auth/login"), timeout=15000)
    print("5. Logged out -> back on login page")

    context.close()
    browser.close()



if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)

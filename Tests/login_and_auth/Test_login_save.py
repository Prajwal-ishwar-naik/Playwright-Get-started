# What this file does: Logs into OrangeHRM Demo once and saves your logged-in session (cookies & localStorage) to state.json.
# test_login_save(): Enters Admin/admin123, waits for the Dashboard heading to confirm login worked,
# then saves the browser's auth state to state.json so future tests can skip the login page and start already logged in.

from playwright.sync_api import Page,expect
def test_login_save(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
    

    # Saves cookies + localStorage to state.json so other tests can reuse this logged-in session
    page.context.storage_state(path="state.json")
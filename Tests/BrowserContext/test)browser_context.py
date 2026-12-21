# What this file does: Practices running two completely isolated browser sessions (like two separate Incognito windows) at the same time on saucedemo.com.
# test_browser_context(): Creates context1 (logs in as standard_user) and context2 (attempts login as locked_out_user)
# so their cookies, storage, and login sessions stay 100% separate inside the same browser.

from playwright.sync_api import Page  # Page = browser tab fixture provided by pytest-playwright


def test_browser_context(page: Page):  # Pytest runs this test and gives us a starting page
    browser = page.context.browser  # Grab the running Browser instance so we can open multiple isolated contexts

    # --- Session 1: standard_user ---
    context1 = browser.new_context()  # Open the 1st isolated browser context (fresh cookies & localStorage)
    page1 = context1.new_page()  # Open a tab inside context1
    page1.goto("https://www.saucedemo.com/")  # Load SauceDemo in session 1
    page1.wait_for_timeout(5000)  # Pause 5 seconds so you can watch session 1 load
    page1.locator("//input[@id='user-name']").fill("standard_user")  # Enter valid username in session 1
    page1.locator("//input[@id='password']").fill("secret_sauce")  # Enter password in session 1
    page1.locator("//input[@id='login-button']").click()  # Click Login (logs into Products page)
    page1.wait_for_timeout(5000)  # Pause 5 seconds to see session 1 logged in

    # --- Session 2: locked_out_user (completely separate from Session 1) ---
    context2 = browser.new_context()  # Open a 2nd isolated browser context (doesn't share session 1's login!)
    page2 = context2.new_page()  # Open a tab inside context2
    page2.goto("https://www.saucedemo.com/")  # Load SauceDemo in session 2
    page2.wait_for_timeout(5000)  # Pause 5 seconds so you can watch session 2 load
    page2.locator("//input[@id='user-name']").fill("locked_out_user")  # Enter locked-out username in session 2
    page2.locator("//input[@id='password']").fill("secret_sauce")  # Enter password in session 2
    page2.locator("//input[@id='login-button']").click()  # Click Login (shows locked-out error in session 2)
    page2.wait_for_timeout(5000)  # Pause 5 seconds to see the locked-out message

    context1.close()  # Close session 1 cleanly
    context2.close()  # Close session 2 cleanly

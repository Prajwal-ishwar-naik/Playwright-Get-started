# What this file does: Practices logging into OrangeHRM Demo using XPath (and commented CSS) selectors.
# test_has_title(): Opens OrangeHRM login, fills Username and Password using XPath locators (//input[@placeholder=...]),
# and clicks the Login submit button.

import re
from playwright.sync_api import Page, expect
def test_has_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    
    #css selectors get through css selector extension
    # page.locator("input[placeholder='Username']").fill("Admin")
    # page.locator("input[placeholder='Password']").fill("admin123")
    # page.locator("button[type='submit']").click()
    # page.wait_for_timeout(5000)
    page.locator("//input[@placeholder='Username']").fill("Admin")
    page.locator("//input[@placeholder='Password']").fill("admin123")
    page.locator("//button[@type='submit']").click()
    page.wait_for_timeout(5000)
# What this file does: Practices basic browser Back and Forward navigation on OrangeHRM Demo.
# test_has_title(): Opens the login page, clicks "Forgot your password?", goes back with page.go_back(),
# and goes forward again with page.go_forward().

import re
from playwright.sync_api import Page, expect
def test_has_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator(".oxd-text.oxd-text--p.orangehrm-login-forgot-header").click()
    page.wait_for_timeout(5000)
    page.go_back()
    page.wait_for_timeout(5000)
    page.go_forward()
    expect(page).to_have_url(re.compile("requestPasswordResetCode"))# if we click on somewhere in butto. or any action if we taken this line holds next execution until the page loads
    
    page.wait_for_timeout(5000)
    
    page.reload()
    expect(page).to_have_url(re.compile("requestPasswordResetCode"))
    page.wait_for_timeout(5000)

# What this file does: Introductory Playwright + pytest example tests on playwright.dev (plus CLI command notes at the bottom).
# test_has_title(): Opens playwright.dev and checks the page title.
# test_get_started_link(): Clicks the "Get started" link and verifies the "Installation" heading is visible.

import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://playwright.dev/")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("Playwright9481532944"))

def test_get_started_link(page: Page):
    page.goto("https://playwright.dev/")

    # Click the get started link.
    page.get_by_role("link", name="Get started").click()

    # Expects page to have a heading with the name of Installation.
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()


#all the possible comands we can try here is 
#pytest test_example.py
#pytest test_example.py --headless
#pytest test_example.py --headed
#pytest test_example.py --browser=chromium
#pytest test_example.py --browser=firefox
#pytest test_example.py --browser=webkit
#pytest test_example.py --browser=chromium --headless
#pytest test_example.py --browser=firefox --headless
#pytest test_example.py --browser=webkit --headless
#pytest test_example.py --browser=chromium --headed --slowmo=1000
#pytest test_example.py --browser=firefox --headed --slowmo=1000
#pytest test_example.py --browser=webkit --headed --slowmo=1000
#pytest test_example.py --browser=chromium --headed --slowmo=1000 --retries=2
#pytest test_example.py --browser=firefox --headed --slowmo=1000 --retries=2
#pytest test_example.py --browser=webkit --headed --slowmo=1000 --retries=2
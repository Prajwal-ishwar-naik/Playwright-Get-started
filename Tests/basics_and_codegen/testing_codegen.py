# What this file does: Standalone Playwright Codegen script (run with `python`, not `pytest`) recorded on playwright.dev.
# run(): Launches Chromium, clicks through the Playwright docs links (Get started -> VS Code -> CI -> Debugging),
# and closes the browser context.

import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://playwright.dev/")
    page.get_by_role("link", name="Get started").click()
    page.get_by_role("link", name="VS Code", exact=True).click()
    page.get_by_role("link", name="Setting up CI", exact=True).click()
    page.get_by_role("link", name="Running and debugging tests").click()
    page.get_by_role("link", name="Run tests in headed mode", exact=True).click()
    page.get_by_role("link", name="Debug tests in UI mode", exact=True).click()
    page.locator("div:nth-child(45) > .codeBlockContent_QJqH > .buttonGroup_M5ko > .clean-btn").click()

    # ---------------------
    context.close()
    


with sync_playwright() as playwright:
    run(playwright)

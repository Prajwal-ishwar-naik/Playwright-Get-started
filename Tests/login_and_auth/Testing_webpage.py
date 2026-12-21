# What this file does: Automates an end-to-end shopping flow on SauceDemo (saucedemo.com).
# test_has_title(): Logs in as standard_user, opens "Sauce Labs Backpack" and "Sauce Labs Bike Light",
# waits for each product detail page (#back-to-products) to finish rendering, clicks Add to cart, and returns to Products.

import re
from playwright.sync_api import Page, expect
def test_has_title(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator("#login-button").click()
    page.get_by_alt_text("Sauce Labs Backpack").click()
    expect(page.locator("#back-to-products")).to_be_visible()  # waits until the product detail page finishes rendering
    page.get_by_role("button", name="Add to cart").click()
    page.locator("#back-to-products").click()
    page.get_by_alt_text("Sauce Labs Bike Light").click()
    expect(page.locator("#back-to-products")).to_be_visible()  # waits until the product detail page finishes rendering
    page.get_by_role("button", name="Add to cart").click()
    page.locator("#back-to-products").click()
    expect(page.get_by_text("Products")).to_be_visible() 
    
    page.wait_for_timeout(5000)      

    #we have many many option to locate the things if some locators not working switch to diffrent
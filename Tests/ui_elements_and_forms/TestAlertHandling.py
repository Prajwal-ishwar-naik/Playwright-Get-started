# What this file does: Practices handling all 3 JavaScript popup dialogs on the-internet.herokuapp.com/javascript_alerts.
# Functions: test_js_alert() accepts a normal alert; test_js_confirmation_cancel() clicks Cancel (dismiss) on a confirm box;
# test_js_prompting_text_accept() types custom text into a prompt box and accepts it—each verifying the #result message.

from playwright.sync_api import Page, expect
def test_js_alert(page:Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.accept())# This is the one major line which used to accept
    page.wait_for_timeout(5000)
    page.locator("button[onclick='jsAlert()']").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")
def test_js_confirmation_cancel(page:Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.dismiss())#this is the major line which used to reject
    page.wait_for_timeout(5000)
    page.locator("button[onclick='jsConfirm()']").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#result")).to_have_text("You clicked: Cancel")
def test_js_prompting_text_accept(page:Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.accept("I am Just Enjoying Playwright ☔️"))#this is the major line which used to accept
    page.wait_for_timeout(5000)
    page.locator("button[onclick='jsPrompt()']").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#result")).to_have_text("You entered: I am Just Enjoying Playwright ☔️")
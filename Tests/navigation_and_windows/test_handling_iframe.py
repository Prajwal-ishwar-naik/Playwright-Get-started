# What this file does: Practices working inside an embedded <iframe> on practice-automation.com/iframes/.
# test_iframes(): Locates #iframe-1 using page.frame_locator() and checks that the iframe body contains "Playwright".

from playwright.sync_api import Page, expect
def test_iframes(page: Page):
    page.goto("https://practice-automation.com/iframes/")
    page.wait_for_timeout(5000)
    top_frame = page.frame_locator("#iframe-1")
    page.wait_for_timeout(5000)
    expect(top_frame.locator("body")).to_contain_text("Testing")
    page.wait_for_timeout(5000)
    botto_frame=page.frame_locator("#iframe-2")
    page.wait_for_timeout(5000)
    expect(botto_frame.locator("body")).to_contain_text("Selenium")
    page.wait_for_timeout(5000)

    #this file does practice of handling iframe
    #what it actually doing is first it is loading the url and waiting for 5 seconds
    #then it is locating the iframe and waiting for 5 seconds
    #then it is checking if the iframe contains the text "Playwright" the use of this we are checking if the iframe is loaded or not
    #then it is waiting for 5 seconds
    #frame_locator is used to locate the iframe
    #expect is used to check if the iframe contains the text "Playwright"
    #to_contain_text is used to check if the iframe contains the text "Playwright"
    #wait_for_timeout is used to wait for 5 seconds
    
    #he doubt as why do we have to check if that iframe contain text or not whats the benfifit of checking that in automation testing ??
    #the answer is: Confirms the iframe actually loaded (not a blank box or 404): The <iframe id="iframe-1"> tag can exist on the main page even if the embedded page inside it fails to load, shows an error, or is blocked. Checking text inside top_frame proves the real content loaded.
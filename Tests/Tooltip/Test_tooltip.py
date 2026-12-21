# What this file does: Practices hovering over an input inside an iframe to trigger and read a tooltip on jqueryui.com/tooltip/.
# test_tooltip(): Enters .demo-frame using frame_locator(), hovers over the #age input box,
# then locates the jQuery UI tooltip inside the iframe, asserts it's visible, and prints its text.

from playwright.sync_api import Page, expect  # Page = browser tab; expect = Playwright auto-waiting assertions


def test_tooltip(page: Page):  # Pytest runs any function starting with "test_" and gives us a browser tab (page)
    page.goto("https://jqueryui.com/tooltip/")  # Open the jQuery UI Tooltip demo page
    page.wait_for_timeout(5000)  # Wait 5 seconds so the page & iframe finish loading visually
    # Note: Whenever an element lives inside an <iframe>, normal page.locator(...) cannot see inside it—
    # you must use page.frame_locator(...) first. Think of an <iframe> like a separate mini webpage
    # inside a locked picture frame: step into the frame before clicking, hovering, or reading inside it!
    frame = page.frame_locator(".demo-frame")  # Switch scope inside the embedded demo <iframe> (class="demo-frame")
    text_box = frame.locator("#age")  # Find the "Your age" input box (id="age") inside that iframe
    text_box.hover()  # Move the mouse cursor over the input box (without clicking) to trigger the tooltip
    page.wait_for_timeout(5000)  # Wait 5 seconds so you can see the tooltip appear on screen
    tooltip_box = frame.locator(".ui-tooltip")  # Locate the popup tooltip inside the same iframe
    print(tooltip_box.text_content())  # Print the raw text inside the tooltip element (even if hidden)
    expect(tooltip_box).to_be_visible()  # Verify that the tooltip is actually visible on screen
    print(tooltip_box.inner_text())  # Print the human-visible rendered text of the tooltip

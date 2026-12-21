# What this file does: Practices logging into OrangeHRM Demo using CSS locators (plus a full Playwright locators & actions cheat sheet below).
# test_has_title(): Opens OrangeHRM login, fills Username and Password, and clicks Login.

import re
from playwright.sync_api import Page, expect
def test_has_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("banner").get_by_alt_text("profile picture").click()
    page.get_by_text("Logout").click()
    page.wait_for_timeout(5000)

    



# PLAYWRIGHT LOCATORS & ACTIONS CHEAT SHEET (when to use & why they matter)
# 

# --- LOCATORS (ordered from most recommended to fallback) ---

# 1. page.get_by_role("button", name="...")
#    Finds elements by accessibility role (button, link, textbox, heading, checkbox).
#    Playwright's #1 choice—matches how users see the page and won't break on CSS changes.

# 2. page.get_by_label("Email")
#    Finds a form input connected to a visible <label> tag.
#    Use this first for standard labeled forms; much cleaner and safer than CSS/XPath.

# 3. page.get_by_placeholder("Username")
#    Finds an <input> by its placeholder hint text inside the box.
#    Great when a form has no <label> tag and only relies on placeholder hints.

# 4. page.get_by_text("Welcome")
#    Finds an element containing the given visible text (supports exact=True or regex).
#    Best for non-interactive elements like headings, banners, alerts, or messages.

# 5. page.get_by_alt_text("Company Logo")
#    Finds an image (<img> or <area>) using its alt attribute.
#    Use whenever you need to verify or click a specific image or icon.

# 6. page.get_by_title("Settings")
#    Finds an element by its HTML title (hover tooltip) attribute.
#    Handy for icon-only buttons whose only text description is a tooltip.

# 7. page.get_by_test_id("login-btn")
#    Finds an element by its data-testid attribute.
#    Rock-solid fallback when visible text changes often (e.g., translations) and you own the HTML.

# 8. page.locator("css_or_xpath")
#    Finds elements using raw CSS selectors (".btn") or XPath ("//div[@id='app']").
#    Last-resort option when semantic locators above don't fit, as layout/style tweaks can break it.

# --- ACTIONS ---

# 1. .click() / .dblclick()
#    Auto-waits until the element is visible and enabled, then single- or double-clicks it.
#    Use .click() for buttons/links and .dblclick() for items that open on double-click.

# 2. .fill("text")
#    Clears any existing value in the input and sets the new text in one shot.
#    Use for almost all normal text fields—fast, clean, and avoids leftover characters.

# 3. .press_sequentially("text", delay=100)
#    Types one character at a time like a real keyboard.
#    Use only when the page reacts to each keystroke (e.g., live search / autocomplete dropdowns).

# 4. .press("Enter")
#    Presses a single key or shortcut (like "Enter", "Tab", "Escape", or "Control+A").
#    Useful for submitting forms via keyboard or testing keyboard shortcuts.

# 5. .check() / .uncheck()
#    Turns a checkbox or radio button on/off, clicking only if it isn't already in that state.
#    Always prefer these over .click() for checkboxes so your test stays predictable.

# 6. .select_option("value_or_label")
#    Picks an option from a native <select> dropdown by value, visible label, or index.
#    Use for standard HTML <select> menus (for custom div dropdowns, .click() the menu and item).

# 7. .hover()
#    Moves the mouse pointer over an element without clicking it.
#    Use to trigger hover dropdown menus, tooltips, or hover-only action buttons.

# 8. .set_input_files("path/to/file.pdf")
#    Attaches one or more files directly to an <input type="file"> element.
#    Use for file uploads without having to deal with the OS file-picker popup.

# 9. .clear()
#    Empties an input field without typing anything new.
#    Handy when testing empty-field validation or resetting a pre-filled form.

# 10. expect(locator).to_be_visible() / locator.wait_for()
#     Smart auto-waiting checks that pause only as long as needed for an element to appear.
#     Prefer these over page.wait_for_timeout() in real tests so they run faster and fail clearly.

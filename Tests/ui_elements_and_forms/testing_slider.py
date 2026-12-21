# What this file does: Practices automating a range slider (<input type="range">) on practice-automation.com/slider/.
# test_slide(): Locates #slideMe, sets it to 35, 60, 0, and 100 using .fill(), and verifies each value with to_have_value().

from playwright.sync_api import Page,expect
def test_slide(page:Page):
    page.goto("https://practice-automation.com/slider/")    
    
    page.wait_for_timeout(1500)
    slider=page.locator("#slideMe")
    expect(slider).to_be_visible(timeout=10000)
    slider.fill("35")
    expect(slider).to_have_value("35")
    page.wait_for_timeout(1500)
    slider.fill("60")
    page.wait_for_timeout(1500)
    expect(slider).to_have_value("60")
    page.wait_for_timeout(5000)
    slider.fill("0")
    page.wait_for_timeout(1500)
    expect(slider).to_have_value("0")
    page.wait_for_timeout(5000)
    slider.fill("100")
    page.wait_for_timeout(1500)
    expect(slider).to_have_value("100")
    page.wait_for_timeout(5000)
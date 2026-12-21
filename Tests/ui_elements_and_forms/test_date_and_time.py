# What this file does: Automates a Flatpickr date & time picker on automationtesting.co.uk/datepicker.html.
# test_login(): Opens #basicDate, types year 2028, selects day 20, sets hour (18), minute (30), and PM,
# then prints and asserts that the selected date-time string in #basicDate contains "2028", "20", and "18:30".

from playwright.sync_api import Page, expect


def test_login(page: Page):
    expected_year = "2028"
    expected_day = "20"
    expected_hour="18"
    expected_minute="30" 
    expected_am_pm="PM"
    page.goto("https://www.automationtesting.co.uk/datepicker.html")
    page.wait_for_timeout(5000)
    date_picker=page.locator("#basicDate")
    date_picker.click()
    page.wait_for_timeout(5000)
    next_month=page.locator(".flatpickr-next-month").first
    next_month.click()
    year_input=page.locator(".numInput.cur-year").first
    year_input.click()
    year_input.type(expected_year)
    page.wait_for_timeout(5000)
    page.locator(f"//span[contains(@class,'flatpickr-day') and text()='{expected_day}']").first.click()
    page.wait_for_timeout(5000)
    hour_input=page.locator(".flatpickr-hour").first
    hour_input.click()
    hour_input.press("Meta+A")
    hour_input.type(expected_hour)
    page.wait_for_timeout(5000)


    minute_input=page.locator(".flatpickr-minute").first
    minute_input.click()
    minute_input.press("Meta+A")
    minute_input.type(expected_minute)


    am_pm=page.locator(".flatpickr-am-pm").first
    current_value=am_pm.text_content()
    if current_value!=expected_am_pm:
        am_pm.click()
    page.wait_for_timeout(5000)
    selected_value=date_picker.input_value()
    print("Selected date and time",selected_value)
    assert expected_year in selected_value
    assert expected_day in selected_value
    assert "18:30" in selected_value
    expect(date_picker).not_to_be_empty()
     
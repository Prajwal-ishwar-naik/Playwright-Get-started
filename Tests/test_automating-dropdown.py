from playwright.sync_api import Page,expect #importing all the classes and methods from the playwright.sync_api
def test_dropdown(page:Page):
    page.goto("https://practice-automation.com/form-fields/")
    page.wait_for_timeout(5000)
    dropdown=page.locator("#automation")
    dropdown.scroll_into_view_if_needed()
    expect(dropdown).to_be_visible()
    options=dropdown.locator("option")
    expect(options).to_have_count(4)
    expected_data=[
        ("default",""),
        ("yes","Yes"),
        ("no","No"),
        ("undecided","Undecided")

    ]
    for i in range(len(expected_data)):
        expect(options.nth(i)).to_have_attribute("value", expected_data[i][0])
        expect(options.nth(i)).to_have_text(expected_data[i][1])

    dropdown.select_option("yes")
    expect(dropdown).to_have_value("yes")
    page.wait_for_timeout(3000)



    #when we have options to select multplit this plenty lines of code helps to select one of them
    
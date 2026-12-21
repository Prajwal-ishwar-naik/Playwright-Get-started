# What this file does: Practices sorting and reading numbers from a sortable web table on practice-automation.com/tables/.
# test_webtable(): Locates the 2nd table (11 rows), clicks "Population (million)" to sort it, loops over data rows (skipping header),
# cleans commas from each population value into floats, and prints the sorted Actual Population List.

from playwright.sync_api import Page,expect
def test_webtable(page:Page):
    page.goto("https://practice-automation.com/tables/")

    page.wait_for_timeout(5000)
    table=page.locator("table").nth(1)
    #we can write the above line as 
    #table=page.locator("#table2")
    page.wait_for_timeout(5000)
    rows=table.locator("tr")
    expect(rows).to_have_count(11)   
    expect(rows.first).to_be_visible()
    page.locator("text=Population (million)").click()
    page.wait_for_timeout(3000)
    population_list = []
    for i in range(1, rows.count()):  # start at 1 to skip the header row (<th>)
        cells = rows.nth(i).locator("td")
        population_text = cells.nth(2).inner_text()
        clean_value = population_text.replace(",", "")
        population = float(clean_value)
        population_list.append(population)
    
    print("Actual Population List :", population_list)
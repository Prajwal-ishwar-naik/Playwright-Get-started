# What this file does: Practices reading and verifying data from a static HTML table on practice-automation.com/tables/.
# test_webtable(): Locates the first <table>, checks it has 4 rows, loops through each row's cells with nth(),
# finds the "Oranges" row, and verifies its Price column is "$3.99".

from playwright.sync_api import Page,expect
def test_webtable(page:Page):
    page.goto("https://practice-automation.com/tables/")

    page.wait_for_timeout(5000)
    table=page.locator("table").first
    page.wait_for_timeout(5000)
    rows=table.locator("tr")
    expect(rows).to_have_count(4)   
    
    
    for i in range(rows.count()):
        cells=rows.nth(i).locator("td")
        if cells.count()>0 and cells.nth(0).inner_text()=="Oranges":
            expect(cells.nth(1)).to_have_text("$5.99")
            break
    # code du line by line explanation illide nodu:
    # Line 3: page.goto(...) -> tables practice webpage na open madutte.
    # Line 5 & 7: wait_for_timeout(5000) -> 5 second wait madutte page/table load aagoke.
    # Line 6: table = page.locator("table").first -> page alli iro modala <table> na select madutte (note: "#table" id hudukutte, "table" tag hudukutte).
    # Line 8: rows = table.locator("tr") -> aa table olage iro ella rows (<tr> tags) na tegedukollutte.
    # Line 9: expect(rows).to_have_count(4) -> aa table alli total 4 rows ideya anta check (verify) madutte.
    # Line 12: for i in range(rows.count()) -> prati row mele loop haaki onde-ondaagi check madutte (0 inda 3 varege).
    # Line 13: cells = rows.nth(i).locator("td") -> aa i-th row olage iro ella data cells (<td>) na tegedukollutte (header row alli <th> irutte, <td> iralla).
    # Line 14: if cells.count() > 0 and cells.nth(0).inner_text() == "Oranges" -> row alli data cells iddu, 1st column (nth(0)) text "Oranges" aagidre matra olage hogutte.
    # Line 15: expect(cells.nth(1)).to_have_text("$3.99") -> "Oranges" row na 2nd column (nth(1), Price) "$3.99" ideya anta verify madutte.
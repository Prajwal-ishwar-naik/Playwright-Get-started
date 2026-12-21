# What this file does: Practices downloading a file and verifying its details on practice-automation.com/file-download/.
# test_file_download(): Clicks Download, catches the file with page.expect_download(), saves it to Downloads/,
# and checks the file name ("test.pdf"), extension (".pdf"), and exact file size (205.74 KB).

from playwright.sync_api import Page,expect
import os
def test_file_download(page:Page):
    page.goto("https://practice-automation.com/file-download/")
    page.wait_for_timeout(3000)
    with page.expect_download() as download_info:
        page.get_by_role("link",name="Download",exact=True).first.click()
    download = download_info.value
    download_path=os.path.join(os.getcwd(),"Downloads",download.suggested_filename)
    print("File downloaded successfully")
    page.wait_for_timeout(5000)
    download.save_as(download_path)
    expected_name="test.pdf"
    assert download.suggested_filename==expected_name
    file_name_only,file_extension=os.path.splitext(download.suggested_filename)
    assert file_extension==".pdf"
    file_size_in_bytes=os.path.getsize(download_path)
    size_in_kb=round(file_size_in_bytes/1024,2)
    expected_kb=205.74
    assert size_in_kb==expected_kb
    print(f"file name is{file_name_only}\nfile extension is{file_extension}\nfile size is{file_size_in_bytes} bytes")
    # If you are automating downloading file just make sure to verify the file_name,extension,size(kb or mb)
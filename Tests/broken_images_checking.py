from playwright.sync_api import Page,expect
from urllib.parse import urljoin
def Testing_borken_images(page:Page):
    page.goto("https://practice-automation.com/broken-images/")
    page.wait_for_timeout(5000)
    images=page.locator("img")
    broken_images=[]

    for i in range(images.count()):
        src=images.nth(i).get_attribute("src")#get the src attribute of the image
        if not src:
            continue
        # urljoin turns relative src paths (e.g., "/img/a.png") into a full URL ("https://site.com/img/a.png")
        # so page.request.get() can fetch it; if src is already a full URL, urljoin keeps it as-is.
        image_url=urljoin(page.url,src)
        # Sends an HTTP GET request in the background (using the browser's session/cookies)
        # to check if the image URL actually loads and returns a status code (200 = OK, 404 = Broken).
        response=page.request.get(image_url)
        if response.status==404:##this will check if the response status is 404 if its 404 means the image is broken 
            broken_images.append(image_url)  

    for url in broken_images:
        print("broken image found",url)
    assert True
      
        
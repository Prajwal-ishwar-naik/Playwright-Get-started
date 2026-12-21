# What this file does: Practices API GET testing using Playwright's APIRequestContext on gorest.co.in/public/v2/users.
# test_get_users(): Sends an authenticated GET request, checks status == 200, prints the users JSON list,
# and verifies the first user has a valid id (> 0) and gender == "female".

from playwright.sync_api import Playwright

def test_get_users(playwright:Playwright):
    request=playwright.request.new_context()
    url="https://gorest.co.in/public/v2/users"
    response=request.get(
        url,
        headers={
            "Authorization": "Bearer **********",
            "Accept": "application/json"
        }
    )
    assert response.status==200
    print(response.status)
    print(response.json())
    first_user = response.json()[0]
    assert first_user["id"] > 0
    assert first_user["gender"] in ["male", "female"]

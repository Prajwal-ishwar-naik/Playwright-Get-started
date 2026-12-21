# What this file does: Practices API POST testing (both positive 201 and negative 422 duplicate check) on gorest.co.in/public/v2/users.
# test_create_user(): Creates a brand-new user with a unique timestamped email and verifies status == 201 (Created).
# test_create_duplicate_user_returns_422(): Posts the same email twice to confirm the server rejects duplicates with 422.

import time
from playwright.sync_api import Playwright

def test_create_user(playwright:Playwright):
    request=playwright.request.new_context()
    url="https://gorest.co.in/public/v2/users"
    payload={
        "name":"Prajwal Ishwar  Naik",
        "email":f"naikprajwal_{int(time.time())}@gmail.com",
        "gender":"male",
        "status":"active"
    }
    response=request.post(
        url,
        data=payload,
        headers={
            "Authorization": "Bearer gorest_29ADQx1r22rSw7zD3SvFktt4pkSkuanbmJKj8s3uAWv4Knxdx",
            "Accept": "application/json"
        }
    )
    assert response.status==201 #201 means succuessfully created i mean posted like wise 200 means OK we got the resul  t 400 means bad request the code for name already exists is 422 
    print(response.status)
    assert response.ok
    print(response.json())


# Negative test: sending the exact same email twice should fail with 422 (Unprocessable Entity)
def test_create_duplicate_user_returns_422(playwright: Playwright):
    request = playwright.request.new_context()
    url = "https://gorest.co.in/public/v2/users"
    headers = {
        "Authorization": "Bearer gorest_29ADQx1r22rSw7zD3SvFktt4pkSkuanbmJKj8s3uAWv4Knxdx",
        "Accept": "application/json",
    }
    payload = {
        "name": "Prajwal Naik",
        "email": f"naikprajwal_dup_{int(time.time())}@gmail.com",
        "gender": "male",
        "status": "active",
    }

    # 1st POST: creates the user for the first time -> 201 Created
    first_response = request.post(url, data=payload, headers=headers)
    assert first_response.status == 201

    # 2nd POST: sends the exact same payload (same email) again -> 422 Duplicate/Validation Error
    duplicate_response = request.post(url, data=payload, headers=headers)
    print("Duplicate status:", duplicate_response.status)
    print("Duplicate error:", duplicate_response.json())
    assert duplicate_response.status == 422
    
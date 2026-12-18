from playwright.sync_api import Playwright

def test_get_users(playwright:Playwright):
    request=playwright.request.new_context()
    url="https://gorest.co.in/public/v2/users"
    response=request.get(
        url,
        headers={
            "Authorization": "Bearer gorest_29ADQx1r22rSw7zD3SvFktt4pkSkuanbmJKj8s3uAWv4Knxdx",
            "Accept": "application/json"
        }
    )
    assert response.status==200
    print(response.status)
    print(response.json())
# What this file does: Practices API Chaining (using the output of one API call as the input to the next) on gorest.co.in/public/v2/users.
# test_get_userid_and_his_details(): First calls GET /users to fetch the users list, grabs the 2nd user's id (users[1]["id"]),
# then passes that id into GET /users/{user_id} to fetch and print that specific user's full details.

from playwright.sync_api import Playwright

def test_get_userid_and_his_details(playwright:Playwright):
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
    users=response.json()
    user_id=users[1]["id"]#geting the second user id 

    #passing that id to here to get entire details  of that particular user

    url2=f"https://gorest.co.in/public/v2/users/{user_id}"
    response2=request.get(
        url2,
        headers={
            "Authorization": "Bearer gorest_29ADQx1r22rSw7zD3SvFktt4pkSkuanbmJKj8s3uAWv4Knxdx",
            "Accept": "application/json"
        }
    )
    user=response2.json()
    print(user)



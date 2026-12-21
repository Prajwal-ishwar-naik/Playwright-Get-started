# What this file does: Practices API Mocking (intercepting a browser request and returning fake data without hitting the real server).
# test_mock_user(): Uses page.route() to catch POST requests to gorest.co.in/public/v2/users, returns fake mock_data (201, id=9999),
# triggers fetch() via page.evaluate(), and asserts the mocked status and id.

from playwright.sync_api import Page, expect  # Page = browser tab; expect = Playwright assertions
import json  # Used to convert our Python dictionary into a JSON text string for the fake response


def test_mock_user(page: Page):  # Pytest automatically runs functions starting with "test_" and gives us a browser tab (page)
    # Step 1: Prepare the fake/dummy JSON data we want the browser to receive instead of hitting the real server
    mock_data = {
        "id": 9999,
        "Name": "Prajwal Ishwar Naik",
        "email": "naikprajwal488@gmail.com",
        "gender": "male",
        "status": "active",
    }

    # Step 2: Set up a middleman (interceptor) on any request matching "**/public/v2/users"
    # Before the request leaves your laptop, Playwright catches it and replies with our fake data
    page.route(
        "**/public/v2/users",  # URL pattern to watch for ("**" matches any domain before /public/v2/users)
        lambda route: route.fulfill(  # Intercept the request and send back a custom fake response
            status=201,  # Fake HTTP status code (201 = Created)
            content_type="application/json",  # Tell the browser the response format is JSON
            headers={"Access-Control-Allow-Origin": "*"},  # Allow fetch() from about:blank without CORS blocking it
            body=json.dumps(mock_data),  # Convert mock_data dict into a JSON string as the response body
        ),
    )

    # Step 3: Listen and wait for the response from "**/public/v2/users" while we trigger the request inside
    with page.expect_response("**/public/v2/users") as response_info:
        # Step 4: Run JavaScript inside the browser tab to fire a POST request (simulating a frontend form submit)
        page.evaluate("""
        fetch("https://gorest.co.in/public/v2/users", {method: "POST"})
        """)

    # Step 5: Extract the JSON body from the intercepted (mocked) response
    body = response_info.value.json()
    print(body)  # Print the fake response in the terminal (visible when running pytest with -s)

    # Step 6: Verify the mocked response status and data match what we expect
    assert response_info.value.status == 201  # Confirm we got the mocked 201 Created status
    assert body["id"] == 9999  # Confirm the returned JSON has our mocked id (9999)

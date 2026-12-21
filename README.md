# Playwright-Get-started

A hands-on learning repository where I practiced end-to-end web automation, API testing, fixtures, and multi-context sessions using **Python**, **Playwright**, and **pytest-playwright**.

---

## Tech Stack

- **Language:** Python 3
- **Browser Automation & API Testing:** [Playwright for Python](https://playwright.dev/python/) (`1.65.3`)
- **Test Runner:** `pytest` (`9.2.0`) + `pytest-playwright` (`0.10.0`)

---

## Project Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Prajwal-ishwar-naik/Playwright-Get-started.git
   cd Playwright-Get-started
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # macOS / Linux
   # venv\Scripts\activate         # Windows
   ```

3. **Install dependencies and browser binaries**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

---

## How to Run the Tests

- **Run all `test_*.py` files at once:**
  ```bash
  ./venv/bin/pytest Tests/
  ```

- **Run a single test file in headed mode (watch the browser):**
  ```bash
  ./venv/bin/pytest Tests/login_and_auth/test_login.py --headed
  ```

- **Show `print()` output and hide pytest warnings:**
  ```bash
  ./venv/bin/pytest Tests/ui_elements_and_forms/sortable_webtable.py -s -W ignore --headed
  ```

- **Run a specific test function (when filename/function doesn't start with `test_`):**
  ```bash
  ./venv/bin/pytest Tests/ui_elements_and_forms/TestAlertHandling.py::test_js_alert --headed
  ```

- **Run standalone `sync_playwright()` scripts (no `pytest`):**
  ```bash
  ./venv/bin/python Tests/basics_and_codegen/testing_codegen.py
  ./venv/bin/python Tests/basics_and_codegen/test_with_codegen.py
  ```

---

## Folder Structure & What We Built

### 1. `Tests/basics_and_codegen/` — Playwright Docs (`https://playwright.dev/` & OrangeHRM Codegen)
| File | What It Does |
| :--- | :--- |
| [test_example.py](Tests/basics_and_codegen/test_example.py) | Verifies the page title on `playwright.dev`, clicks **Get started**, and asserts the **Installation** heading is visible. |
| [testing_codegen.py](Tests/basics_and_codegen/testing_codegen.py) | Standalone `sync_playwright()` script recorded with `playwright codegen` navigating Playwright docs. |
| [test_with_codegen.py](Tests/basics_and_codegen/test_with_codegen.py) | Full Codegen flow on OrangeHRM Demo with `slow_mo=1000` and smart `expect(...)` waits: login, open/close About modal, and logout. |

### 2. `Tests/login_and_auth/` — OrangeHRM Demo, SauceDemo & Auth State Reuse
| File | What It Does |
| :--- | :--- |
| [test_login.py](Tests/login_and_auth/test_login.py) | Logs into OrangeHRM using CSS locators and includes a Playwright locators & actions cheat sheet. |
| [test_css_selector.py](Tests/login_and_auth/test_css_selector.py) | Logs into OrangeHRM using XPath locators (`//input[@placeholder=...]`). |
| [Test_login_save.py](Tests/login_and_auth/Test_login_save.py) | Logs into OrangeHRM once and saves cookies + `localStorage` into `state.json` via `storage_state()`. |
| [Test_reuse_login_state.py](Tests/login_and_auth/Test_reuse_login_state.py) | Loads `state.json` into a new context (`storage_state="state.json"`) to open the Dashboard directly without logging in again. |
| [Testing_webpage.py](Tests/login_and_auth/Testing_webpage.py) | End-to-end SauceDemo (`saucedemo.com`) shopping flow: login, open products, wait for `#back-to-products`, add to cart, and return. |

### 3. `Tests/navigation_and_windows/` — Navigation, Tabs & Iframes
| File | What It Does |
| :--- | :--- |
| [test_browser_navigation.py](Tests/navigation_and_windows/test_browser_navigation.py) | Tests `page.go_back()` and `page.go_forward()` on OrangeHRM Demo. |
| [sync_async_api.py](Tests/navigation_and_windows/sync_async_api.py) | Practices `go_back()`, `go_forward()`, and `page.reload()` with `expect(page).to_have_url(...)` waits. |
| [Automate_newtab.py](Tests/navigation_and_windows/Automate_newtab.py) | Opens a popup tab via `page.expect_popup()` on `practice-automation.com/window-operations/`, checks its URL, and switches back with `bring_to_front()`. |
| [test_handling_iframe.py](Tests/navigation_and_windows/test_handling_iframe.py) | Targets `#iframe-1` on `practice-automation.com/iframes/` using `page.frame_locator()` and verifies text inside the frame. |

### 4. `Tests/ui_elements_and_forms/` — Alerts, Dropdowns, Sliders, Tables, DatePicker & Images
| File | What It Does |
| :--- | :--- |
| [TestAlertHandling.py](Tests/ui_elements_and_forms/TestAlertHandling.py) | Handles JS Alert, JS Confirm (Cancel), and JS Prompt with text on `the-internet.herokuapp.com/javascript_alerts`. |
| [test_automating-dropdown.py](Tests/ui_elements_and_forms/test_automating-dropdown.py) | Validates `<option>` values/text in `#automation` and selects `"Yes"` with `select_option("yes")` on `practice-automation.com/form-fields/`. |
| [testing_slider.py](Tests/ui_elements_and_forms/testing_slider.py) | Moves `#slideMe` range slider to `35`, `60`, `0`, and `100` and asserts each value on `practice-automation.com/slider/`. |
| [test_date_and_time.py](Tests/ui_elements_and_forms/test_date_and_time.py) | Automates the Flatpickr date & time picker (year, day, hour, minute, AM/PM) on `automationtesting.co.uk/datepicker.html`. |
| [test_webtable.py](Tests/ui_elements_and_forms/test_webtable.py) | Reads a static table on `practice-automation.com/tables/` using `.nth()` and asserts `"Oranges"` costs `"$3.99"`. |
| [sortable_webtable.py](Tests/ui_elements_and_forms/sortable_webtable.py) | Sorts the second table by **Population (million)**, parses numeric values, and prints the sorted list. |
| [broken_images_checking.py](Tests/ui_elements_and_forms/broken_images_checking.py) | Checks all `<img>` tags on `practice-automation.com/broken-images/` via `urljoin()` + `page.request.get()` for `404`s. |

### 5. `Tests/files_and_media/` — File Downloads & Screencast Recording
| File | What It Does |
| :--- | :--- |
| [File_download_test.py](Tests/files_and_media/File_download_test.py) | Captures `test.pdf` via `page.expect_download()` on `practice-automation.com/file-download/` and verifies name, extension, and size (`205.74 KB`). |
| [Screen_cast_test.py](Tests/files_and_media/Screen_cast_test.py) | Records a `1920x1080` `.webm` screencast of OrangeHRM login with `page.screencast.start()`, `show_actions()`, `show_chapter()`, and `stop()`. |

### 6. `Tests/api_testing/` — GoREST Public API (`https://gorest.co.in/public/v2/users`)
| File | What It Does |
| :--- | :--- |
| [api_testing_get.py](Tests/api_testing/api_testing_get.py) | Sends an authenticated `GET` request, asserts `200`, and checks the first user's `id` and `gender`. |
| [api_testing_post.py](Tests/api_testing/api_testing_post.py) | Positive `POST` (`201 Created` with unique timestamped email) + negative `POST` (`422` duplicate email check). |
| [apichain_testing.py](Tests/api_testing/apichain_testing.py) | API Chaining: fetches users list, extracts `users[1]["id"]`, and queries `GET /users/{user_id}` for full details. |
| [testing_mock_api.py](Tests/api_testing/testing_mock_api.py) | Mocks `POST **/public/v2/users` using `page.route()` + `route.fulfill(status=201, ...)` without hitting the real server. |

### 7. `Tests/Fixture/` & `Tests/BrowserContext/` — Custom Fixtures, Tooltips & Multi-Session Contexts
| File | What It Does |
| :--- | :--- |
| [Tests/Fixture/conftest.py](Tests/Fixture/conftest.py) | Defines the custom `logged_in_page` fixture (login setup + `yield page` + cleanup) and "Why Fixtures Matter" notes. |
| [Tests/Fixture/test_dashboard.py](Tests/Fixture/test_dashboard.py) | Verifies the OrangeHRM Dashboard using `logged_in_page` without repeating login steps. |
| [Tests/Fixture/fixture_2/conftest.py](Tests/Fixture/fixture_2/conftest.py) | Composable 2nd fixture `admin_page(logged_in_page)` that navigates to the Admin / System Users page. |
| [Tests/Fixture/fixture_2/test_admin.py](Tests/Fixture/fixture_2/test_admin.py) | Tests the Admin page using `admin_page`. |
| [Tests/Tooltip/Test_tooltip.py](Tests/Tooltip/Test_tooltip.py) | Enters `.demo-frame` iframe on `jqueryui.com/tooltip/`, hovers `#age`, and verifies `.ui-tooltip` text. |
| [Tests/BrowserContext/test)browser_context.py](Tests/BrowserContext/test)browser_context.py) | Runs two isolated `BrowserContext` sessions (`standard_user` vs `locked_out_user`) simultaneously on `saucedemo.com`. |

---

## Notes

- Setup notes are kept in [details.txt](details.txt).
- `venv/`, caches, `Downloads/`, `state.json`, and generated `*.webm` files are excluded via `.gitignore`.

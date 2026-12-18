# Playwright-Get-started

A hands-on learning repository where I practiced end-to-end web automation using **Python**, **Playwright**, and **pytest-playwright**. Each script in `Tests/` focuses on a real browser automation concept—from basic logins and Codegen scripts to iframes, web tables, alerts, date pickers, and screencast recording.

---

## Tech Stack

- **Language:** Python 3
- **Browser Automation:** [Playwright for Python](https://playwright.dev/python/) (`1.65.3`)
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
  pytest Tests/
  ```

- **Run a single test file in headed mode (watch the browser):**
  ```bash
  pytest Tests/test_login.py --headed
  ```

- **Show `print()` output and hide pytest warnings:**
  ```bash
  pytest Tests/sortable_webtable.py -s -W ignore --headed
  ```

- **Run a specific test function (useful when the file/function doesn't start with `test_`):**
  ```bash
  pytest Tests/TestAlertHandling.py::test_js_alert --headed
  ```

- **Run standalone `sync_playwright()` scripts (no `pytest`):**
  ```bash
  python Tests/testing_codegen.py
  python Tests/test_with_codegen.py
  ```

- **Record a Playwright Trace for debugging:**
  ```bash
  pytest Tests/test_login.py --tracing=on
  playwright show-trace test-results/<folder>/trace.zip
  ```

---

## What We Built & Tested (Website by Website)

### 1. Playwright Official Docs — `https://playwright.dev/`
| File | What It Does |
| :--- | :--- |
| [Tests/test_example.py](Tests/test_example.py) | Verifies the page title contains `"Playwright"`, clicks the **Get started** link, and asserts the **Installation** heading is visible. |
| [Tests/testing_codegen.py](Tests/testing_codegen.py) | A standalone `sync_playwright()` script recorded with `playwright codegen` that navigates through Playwright's docs links. |

### 2. OrangeHRM Demo — `https://opensource-demo.orangehrmlive.com/`
| File | What It Does |
| :--- | :--- |
| [Tests/test_login.py](Tests/test_login.py) | Logs into OrangeHRM using CSS locators and includes a commented cheat sheet of Playwright locators and actions at the bottom. |
| [Tests/test_css_selector.py](Tests/test_css_selector.py) | Logs into OrangeHRM using XPath locators (`//input[@placeholder=...]`). |
| [Tests/test_browser_navigation.py](Tests/test_browser_navigation.py) | Tests browser history controls: clicks *Forgot your password?*, navigates back with `page.go_back()`, and goes forward again with `page.go_forward()`. |
| [Tests/sync_async_api.py](Tests/sync_async_api.py) | Practices `go_back()`, `go_forward()`, and `page.reload()` while waiting on URL changes with `expect(page).to_have_url(...)`. |
| [Tests/test_with_codegen.py](Tests/test_with_codegen.py) | Full Codegen flow with `slow_mo=1000` and smart `expect(...)` waits: logs in, opens the **About** modal, closes it, logs out, and verifies return to the login page. |
| [Tests/Screen_cast_test.py](Tests/Screen_cast_test.py) | Sets a `1920x1080` viewport and records a `.webm` video of the login flow using `page.screencast.start()`, `show_actions()`, `show_chapter()`, and `stop()`. |

### 3. SauceDemo — `https://www.saucedemo.com/`
| File | What It Does |
| :--- | :--- |
| [Tests/Testing_webpage.py](Tests/Testing_webpage.py) | Logs in as `standard_user`, opens *Sauce Labs Backpack* and *Sauce Labs Bike Light*, waits for the React detail view (`#back-to-products`) to render, adds both to the cart, and returns to the Products list. |

### 4. The Internet (Herokuapp) — `https://the-internet.herokuapp.com/javascript_alerts`
| File | What It Does |
| :--- | :--- |
| [Tests/TestAlertHandling.py](Tests/TestAlertHandling.py) | Handles all three JavaScript dialog types using `page.once("dialog", ...)`: accepts a JS Alert, dismisses a JS Confirm (`Cancel`), and enters custom text into a JS Prompt, verifying `#result` after each. |

### 5. Practice Automation — `https://practice-automation.com/`
| File | What It Does |
| :--- | :--- |
| [Tests/test_handling_iframe.py](Tests/test_handling_iframe.py) | Targets `#iframe-1` on `/iframes/` using `page.frame_locator()` and verifies the embedded frame contains `"Playwright"`. |
| [Tests/test_automating-dropdown.py](Tests/test_automating-dropdown.py) | On `/form-fields/`, counts `<option>` elements in `#automation`, validates their values and visible text, selects `"Yes"` with `select_option("yes")`, and asserts the selected value. |
| [Tests/test_webtable.py](Tests/test_webtable.py) | On `/tables/`, loops through static table rows using `.nth()`, finds `"Oranges"`, and asserts its price is `"$3.99"`. |
| [Tests/sortable_webtable.py](Tests/sortable_webtable.py) | Clicks **Population (million)** to sort the second table, skips the header row, parses the numeric population values into a Python list, and prints them. |
| [Tests/broken_images_checking.py](Tests/broken_images_checking.py) | On `/broken-images/`, loops over every `<img>` tag, resolves relative `src` paths with `urljoin()`, sends a background HTTP GET via `page.request.get()`, and checks for `404` broken images. |
| [Tests/testing_slider.py](Tests/testing_slider.py) | On `/slider/`, moves `#slideMe` to `35`, `60`, `0`, and `100` using `.fill()` and verifies each value with `expect(slider).to_have_value(...)`. |
| [Tests/File_download_test.py](Tests/File_download_test.py) | On `/file-download/`, captures a file download via `page.expect_download()`, saves `test.pdf` into `Downloads/`, and verifies the filename, `.pdf` extension, and file size (`205.74 KB`). |

### 6. AutomationTesting DatePicker — `https://www.automationtesting.co.uk/datepicker.html`
| File | What It Does |
| :--- | :--- |
| [Tests/test_date_and_time.py](Tests/test_date_and_time.py) | Automates the Flatpickr date & time widget: sets the year (`2028`), picks day `20`, sets hour (`18`), minute (`30`), and `PM`, then verifies the formatted date-time string in `#basicDate`. |

### 7. GoREST Public API — `https://gorest.co.in/public/v2/users`
| File | What It Does |
| :--- | :--- |
| [Tests/api_testing.py](Tests/api_testing.py) | Uses Playwright's `playwright.request.new_context()` to send an authenticated `GET` request to the GoREST `/public/v2/users` endpoint, asserts HTTP `200`, and prints the JSON response. |

---

## Notes

- Detailed setup notes are also kept in [details.txt](details.txt).
- `venv/`, caches, and generated `.webm` recordings are excluded via `.gitignore`.

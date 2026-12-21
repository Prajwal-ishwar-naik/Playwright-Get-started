# What this file does: Practices recording a video screencast of a browser test on OrangeHRM Demo.
# test_screencast(): Sets a 1920x1080 screen, starts page.screencast recording with action highlights & chapter title,
# logs into OrangeHRM, waits for the Dashboard to appear, and saves the video as Tests/screencast.webm.

from pathlib import Path
from playwright.sync_api import Page,expect
def test_screencast(page:Page):
    page.set_viewport_size(
        {"width" : 1920,
        "height":1080
}
    )
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_timeout(5000)
    page.screencast.start(
        path=str(Path(__file__).parent / "screencast.webm")
    )    
    page.wait_for_timeout(5000)
    page.screencast.show_actions(
        position="top-right",
        duration=2000,
        font_size=22
    )
    
    page.screencast.show_chapter(
        title="OrangeHRM ScreenCastDemo",
        description="This is Demo Chapter",
        duration=5000
    )

    username=page.locator("input[name='username']")
    username.click()
    username.fill("Admin")
    page.wait_for_timeout(1500)

    password=page.locator("input[name='password']")
    password.click()
    password.fill("admin123")
    page.wait_for_timeout(1500)

    submiting=page.locator("button[type='submit']")
    submiting.click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible(timeout=15000)
    page.wait_for_timeout(3000)
    page.screencast.stop()


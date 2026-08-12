import time
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir=".",
            record_video_size={"width": 1280, "height": 720}
        )
        page = context.new_page()

        page.goto("http://localhost:8000/git-cheatsheet.html")
        page.wait_for_selector(".tsec-hdr")

        time.sleep(1)

        page.evaluate("""
            const c = document.getElementById('card-clone');
            const main = document.querySelector('.main');
            main.scrollTop = c.offsetTop;
            main.dispatchEvent(new Event('scroll'));
        """)

        time.sleep(1) # Wait for scroll event to fire and update UI

        assert page.locator("#tcmd-clone").get_attribute("aria-current") == "true", "clone command should be active"

        # Take a screenshot
        page.screenshot(path="screenshot.png")

        context.close()
        browser.close()

        print("Tests passed successfully!")

if __name__ == "__main__":
    main()

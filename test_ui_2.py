from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://localhost:8000/git-cheatsheet.html")

        # Test clear search button tooltip
        page.locator("#srchInput").fill("a")
        page.locator("#srchClear").hover()
        page.screenshot(path="screenshot-hover.png")

        # Test escape hides tooltip
        page.keyboard.press("Escape")
        page.screenshot(path="screenshot-escape.png")

        browser.close()

if __name__ == "__main__":
    main()

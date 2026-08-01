from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("file://" + __import__('os').path.abspath("git-cheatsheet.html"))

        page.screenshot(path="screenshot.png")
        browser.close()

if __name__ == "__main__":
    main()

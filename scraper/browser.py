from playwright.sync_api import sync_playwright

USER_DATA_DIR = "browser_data"


class Browser:

    def __init__(self):
        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            viewport={
                "width": 1500,
                "height": 900
            }
        )

        self.page = self.browser.new_page()

    def goto(self, url):
        print(f"Opening {url}") 
        self.page.goto(
             url,
    wait_until="domcontentloaded",
    timeout=60000
        )
        print("Page loaded")
        self.page.locator("h2").first.wait_for(timeout=20000)
        self.page.wait_for_timeout(3000)

        return self.page

    def close(self):

        self.browser.close()
        self.playwright.stop()
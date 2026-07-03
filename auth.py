from playwright.sync_api import sync_playwright

USER_DATA_DIR = "browser_data"


def get_browser():

    playwright = sync_playwright().start()

    browser = playwright.chromium.launch_persistent_context(
        user_data_dir=USER_DATA_DIR,
        headless=False,
        viewport={"width": 1400, "height": 900}
    )

    return playwright, browser
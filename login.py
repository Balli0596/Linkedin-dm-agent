from auth import get_browser

playwright, browser = get_browser()

page = browser.new_page()

page.goto("https://www.linkedin.com/login")

print("\nLogin manually.")
print("After login press ENTER.")

input()

browser.close()
playwright.stop()
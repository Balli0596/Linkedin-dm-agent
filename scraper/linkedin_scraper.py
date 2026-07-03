# from auth import get_browser
# import selectors


# def scrape_profile(url):

#     playwright, browser = get_browser()

#     page = browser.new_page()

#     page.goto(url, wait_until="networkidle")

#     page.wait_for_timeout(3000)

#     profile = {

#         "name": "",

#         "headline": "",

#         "about": "",

#         "recent_posts": ""

#     }

#     try:

#         name = page.locator(selectors.NAME).first.text_content()

#         if name:
#             profile["name"] = name.strip()

#     except:
#         pass

#     try:

#         headline = page.locator(
#             selectors.HEADLINE
#         ).first.text_content()

#         if headline:
#             profile["headline"] = headline.strip()

#     except:
#         pass

#     browser.close()
#     playwright.stop()

#     return profile
from .browser import Browser
from .profiles import extract_profile


def scrape_profile(url):

    browser = Browser()

    page = browser.goto(url)

    profile = extract_profile(page)

    browser.close()

    return profile
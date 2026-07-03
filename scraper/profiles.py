# from .utils import clean_text


# NAME_SELECTORS = [
#     "h1",
#     "h2",

#     # Future fallback selectors
#     '[data-anonymize="person-name"]',
#     '[data-testid="profile-name"]'
# ]


# # def extract_name(page):
# #     """
# #     Extract the LinkedIn profile name.
# #     """

# #     for selector in NAME_SELECTORS:

# #         try:
# #             locator = page.locator(selector).second

# #             # Skip if element doesn't exist
# #             if locator.count() == 0:
# #                 continue

# #             text = locator.text_content(timeout=3000)

# #             if not text:
# #                 continue

# #             text = clean_text(text)

# #             # Ignore empty or very short values
# #             if len(text) < 3:
# #                 continue

# #             print(f"[✓] Name extracted using: {selector}")

# #             return text

# #         except Exception:
# #             continue

# #     print("[✗] Could not extract name")

# #     return ""
# from .utils import clean_text

# def extract_name(page):
#     """
#     Extract the LinkedIn profile name.
#     """

#     try:
#         main = page.locator("main")

#         name = (
#             main
#             .locator("h2")
#             .first
#             .text_content(timeout=5000)
#         )

#         if name:
#             return clean_text(name)

#     except Exception as e:
#         print(f"[Name Error] {e}")

#     return ""
# from .utils import clean_text

# def extract_headline(page):

#     try:

#         main = page.locator("main")

#         paragraphs = main.locator("p")

#         print(f"\nTotal P tags inside main: {paragraphs.count()}\n")

#         for i in range(paragraphs.count()):

#             text = paragraphs.nth(i).text_content()

#             print(f"{i} -> {clean_text(text)}")

#     except Exception as e:

#         print(e)

#     return ""
# # -----------------------------
# def extract_profile(page):

#     profile = {

#         "name": extract_name(page),

#         "headline": extract_headline(page),

#         "about": "",

#         "recent_posts": ""

#     }

#     return profile
from .utils import clean_text


def extract_name(page):
    try:
        main = page.locator("main")

        name = (
            main
            .locator("h2")
            .first
            .text_content(timeout=5000)
        )

        return clean_text(name)

    except Exception as e:
        print(f"[Name Error] {e}")
        return ""


def extract_headline(page):
    try:
        main = page.locator("main")

        paragraphs = main.locator("p")

        # Skip "· 3rd"
        for i in range(paragraphs.count()):

            text = clean_text(
                paragraphs.nth(i).text_content()
            )

            if not text:
                continue

            # Ignore connection labels
            if text.startswith("·"):
                continue

            # Ignore location
            if "United States" in text:
                continue

            # Ignore company/education line
            if "·" in text:
                continue

            # First long sentence is the headline
            if len(text) > 30:
                return text

    except Exception as e:
        print(f"[Headline Error] {e}")

    return ""

def extract_about(page):

    try:

        about = (
            page
            .locator('[data-testid="expandable-text-box"]')
            .first
            .inner_text(timeout=5000)
        )

        return clean_text(about)

    except Exception as e:

        print(f"[About Error] {e}")

    return ""
from .posts import extract_recent_posts


def extract_profile(page):

    return {

        "name": extract_name(page),

        "headline": extract_headline(page),

        "about": extract_about(page),
         "recent_posts": []
    }
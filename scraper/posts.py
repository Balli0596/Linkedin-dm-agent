from .utils import clean_text


def extract_recent_posts(page):

    posts = []

    try:

        paragraphs = page.locator("main p")

        print("\n===== POSSIBLE POSTS =====\n")

        for i in range(paragraphs.count()):

            text = clean_text(
                paragraphs.nth(i).text_content()
            )

            if len(text) > 100:
                print(f"{i} -> {text[:120]}...\n")

    except Exception as e:

        print(e)

    return posts
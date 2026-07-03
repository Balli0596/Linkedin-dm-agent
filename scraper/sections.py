from scraper.utils import clean_text


def get_expandable_text(page, heading):

    try:

        heading_locator = page.get_by_role(
            "heading",
            name=heading
        )

        text = (
            heading_locator
            .locator(
                "xpath=following::span[@data-testid='expandable-text-box'][1]"
            )
            .text_content()
        )

        return clean_text(text)

    except Exception:

        return ""
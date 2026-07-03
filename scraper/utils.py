import re


def clean_text(text: str) -> str:
    if not text:
        return ""

    # Replace multiple spaces/newlines
    text = re.sub(r"\s+", " ", text)

    # Remove LinkedIn "... more"
    text = text.replace("… more", "")
    text = text.replace("... more", "")

    return text.strip()
from typing import TypedDict

class DMState(TypedDict):
    linkedin_url: str

    name: str
    headline: str
    about: str
    recent_posts: str

    prompt: str

    generated_dm: str

    score: int

    status: str
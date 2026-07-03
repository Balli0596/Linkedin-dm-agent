from scraper import scrape_profile
from sarvamai import SarvamAI
import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
def fetch_profile(state):

    try:

        profile = scrape_profile(state["linkedin_url"])

    except Exception:

        profile = {

            "name": "Unknown",

            "headline": "",

            "about": "",

            "recent_posts": ""

        }
    if not profile.get("name"):
        state["status"] = "SCRAPE_FAILED"
        return state
    state["name"] = profile["name"]
    state["headline"] = profile["headline"]
    state["about"] = profile["about"]
    state["recent_posts"] = profile["recent_posts"]
    return state

# client = SarvamAI(
#     api_subscription_key=os.getenv("SARVAM_API_KEY"),
# )
# def generate_dm(state):

#     print("Calling Sarvam...")

#     response = client.chat.completions(
#         model="sarvam-30b",
#         messages=[
#             {
#                 "role": "user",
#                 "content": state["prompt"]
#             }
#         ],
#         reasoning_effort="low",
#         temperature=0.3,
#         top_p=1,
#         max_tokens=2500,
#     )

#     print("Sarvam Response Received")

#     state["generated_dm"] = response.choices[0].message.content

#     print(state["generated_dm"])

#     return state
def generate_dm(state):

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=state["prompt"]
        )

        state["generated_dm"] = response.text.strip()

    except Exception as e:

        print(f"[Gemini Error] {e}")

        state["generated_dm"] = "Failed to generate DM."

    return state
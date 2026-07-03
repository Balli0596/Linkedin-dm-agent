def build_prompt(state):

    prompt = f"""
You are writing a LinkedIn connection request.

IMPORTANT:

You are writing ON BEHALF OF THE USER.

You are NOT the profile owner.

Never pretend to be the person whose profile is provided.

Never write in first person as the recipient.

Write as someone who has just viewed their LinkedIn profile and wants to connect.

Rules:

- 50–80 words.
- Friendly.
- Mention ONE specific detail.
- Do not invent information.
- No emojis.
- No markdown.
- No subject line.
- Return ONLY the message.

Profile

Name:
{state["name"]}

Headline:
{state["headline"]}

About:
{state["about"][:]}

"""
    state["prompt"] = prompt
    return state

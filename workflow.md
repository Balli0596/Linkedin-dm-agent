# LinkedIn Outreach Automation Workflow

## Overview

This project automates the process of generating personalized LinkedIn outreach messages using profile information and a Large Language Model (Sarvam).

---

## Workflow

```text
                +----------------------+
                |   Input CSV File     |
                | (LinkedIn Profile URLs)
                +----------+-----------+
                           |
                           v
                +----------------------+
                |   Read CSV Records   |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |  LangGraph Workflow  |
                +----------+-----------+
                           |
          +----------------+----------------+
          |                                 |
          v                                 |
 +----------------------+                   |
 |  Fetch Profile Node  |                   |
 |----------------------|                   |
 | Playwright opens     |                   |
 | LinkedIn profile     |                   |
 |                      |                   |
 | Extract:             |                   |
 | • Name               |                   |
 | • Headline           |                   |
 | • About              |                   |
 +----------+-----------+                   |
            |                               |
            v                               |
 +----------------------+                   |
 | Build Prompt Node    |                   |
 |----------------------|                   |
 | Creates a            |                   |
 | personalized prompt  |                   |
 | using profile data   |                   |
 +----------+-----------+                   |
            |                               |
            v                               |
 +----------------------+                   |
 | Generate DM Node     |                   |
 |----------------------|                   |
 | Sarvam LLM generates |
 | personalized first   |
 | outreach message     |
 +----------+-----------+                   |
            |                               |
            +---------------+---------------+
                            |
                            v
                +----------------------+
                | Save Output to CSV   |
                |----------------------|
                | Name                 |
                | LinkedIn URL         |
                | Headline             |
                | Generated DM         |
                +----------------------+
```

---

## Technology Stack

- Python
- LangGraph
- Playwright
- Sarvam LLM API
- Pandas
- CSV

---

## LangGraph Flow

```
START
   │
   ▼
fetch_profile
   │
   ▼
build_prompt
   │
   ▼
generate_dm
   │
   ▼
END
```

---

## Input

- CSV containing LinkedIn profile URLs.

## Processing

For each profile:

1. Open LinkedIn profile using Playwright.
2. Extract Name, Headline, and About section.
3. Build a personalized prompt.
4. Generate a personalized LinkedIn DM using Sarvam LLM.
5. Store the generated message.

## Output

A CSV file containing:

- Name
- LinkedIn URL
- Headline
- Generated Personalized DM

---

## Future Improvements

- Recent post extraction
- Google Sheets integration
- DM quality evaluation
- Retry mechanism for failed scraping
- Better prompt optimization
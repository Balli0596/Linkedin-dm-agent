# LinkedIn DM Agent

An AI-powered LinkedIn outreach automation project built using LangGraph, Playwright, and Gemini 2.5 Flash.

## Features

- Scrapes LinkedIn profiles
- Extracts Name, Headline, and About section
- Generates personalized outreach messages
- Batch processing using CSV
- Exports generated DMs to CSV

## Tech Stack

- Python
- LangGraph
- Playwright
- Gemini 2.5 Flash
- Pandas

## Workflow

CSV → Playwright → Profile Extraction → Prompt Builder → Gemini → CSV Output

## Installation

```bash
git clone https://github.com/yourusername/linkedin-dm-agent.git

cd linkedin-dm-agent

pip install -r requirements.txt

playwright install chromium
```

## Environment Variables

Create a `.env`

```
GEMINI_API_KEY=YOUR_API_KEY
```

## Run

```bash
python app.py
```
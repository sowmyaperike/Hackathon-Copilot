# Hackathon Copilot

Paste a hackathon problem statement, your team size, hours and skills. Get a scoped MVP,
a "do NOT build" list, an hour-by-hour timeline, roles, a 3-minute demo script, risks,
and a harsh simulated judge score.

**Live demo:** <add link>

![demo](<add GIF>)

## Why
In an 8-hour hackathon most teams lose by over-scoping, not under-building.

## How it works
Streamlit UI -> Gemini with a Pydantic response schema -> structured plan rendered in the app.
Hard constraints (reserved demo hour, max 4 features, mandatory cut list) are enforced in the prompt.

## Tested on
| Problem statement | Did the plan fit the time? | What I changed |
|---|---|---|
| <fill> | | |

## Run locally
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key
    streamlit run app.py

## Limitations
Judge scores are an AI estimate, not a real evaluation.

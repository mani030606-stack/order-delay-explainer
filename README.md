# E-commerce Order Delay Explainer (AI-18)

## Problem and Dataset Source
Operations staff need to find delayed orders and send safe status updates. The data in `data/orders.csv` is synthetic (150 rows, made by `generate_data.py`), with no names or addresses.

Assumptions: an undelivered order is delayed once the "As of date" passes its promised date. Delay rate = delayed orders / all valid orders.

## AI Workflow and Prompts
Pandas computes all delays and rates. AI writes messages, classifies notes and summarises the tables. Python rejects unsafe messages (3 attempts, then a fixed fallback). See `prompts/prompts.md`.

## Model Used
openai/gpt-oss-20b via Groq API

## Test Results
_Fill in after running `test-log.md`._

## Improvement and Re-test
Generate 10 messages, save the CSV, replace MESSAGE_PROMPT with version 2 from `prompts/prompts.md`, restart, and generate the same 10. Compare word count, tone and number of fallbacks. Result: _write what you actually saw, even if it did not help._

## Responsible AI Checks
- [ ] Tone is apologetic, not defensive
- [ ] No courier names, dates or internal notes in messages
- [ ] No customer names, addresses or real data
- [ ] Messages reviewed by a person before sending (the automatic check cannot catch every phrasing)

## Live App Link
_Add after deployment._

## Run locally
1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your key
3. `streamlit run app.py`

## Push and deploy
1. `git init`, then commit in steps: data generator; app and dashboard; prompts; test log and README
2. Push to GitHub (check that `.env` is not included)
3. On Streamlit Community Cloud, create an app with `app.py`
4. In app Settings > Secrets add `GROQ_API_KEY = "your_key"`

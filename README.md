# Gemini Research Agent

A multi-phase AI research agent built with Google's Gemini models and Streamlit.

## Origin

This project is based on [Shubham Saboo's](https://github.com/Shubhamsaboo/awesome-llm-apps) excellent tutorial on building a research agent with the Google Interactions API. The original tutorial uses the `deep-research-pro-preview-12-2025` agent, which requires access to Google's Interactions API — not yet available in all regions.

This version replaces the deep research agent with `gemini-2.5-pro` via the standard Interactions API, making it accessible without preview access.

## What It Does

Three-phase research workflow:

1. **Plan** — Gemini 3 Flash breaks your research goal into 5-8 specific tasks
2. **Research** — Gemini 2.5 Pro investigates your selected tasks
3. **Synthesise** — Gemini 3 Pro writes an executive report with a TL;DR infographic

## Setup

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run research_planner_executor_agent.py`
4. Enter your Gemini API key in the sidebar (get one at https://aistudio.google.com/api-keys)

## Requirements

- Python 3.12+
- A Gemini API key with access to Gemini 2.5 Pro and Gemini 3 preview models

## Credits

Original tutorial and code by [Shubham Saboo](https://github.com/Shubhamsaboo/awesome-llm-apps). Modified to work without Google Interactions API preview access.

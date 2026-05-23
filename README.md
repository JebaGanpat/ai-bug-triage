# AI Bug Triage Assistant

A Python tool that uses the OpenAI API to automatically triage software bug reports.

## What it does
- Accepts a bug report as input
- Uses GPT-4o-mini to analyse the bug
- Returns severity rating, likely root cause, and investigation steps
- Saves results to a file per bug ID, appending each new triage so you can track a bug over time

## Technologies
- Python 3.12
- OpenAI API (gpt-4o-mini)

## How to run
1. Install dependency: pip install openai
2. Set your API key: $env:OPENAI_API_KEY = "your-key-here"
3. Run: python triage.py
4. Enter a bug ID (e.g. BUG-123)
5. Paste your bug report and press Enter twice

## Example output
SEVERITY: High
ROOT CAUSE: Compatibility issue introduced in recent release affecting Safari browsers
INVESTIGATION STEPS:
1. Reproduce the issue on latest Safari version
2. Review codebase changes from the release date
3. Check browser console for JavaScript errors

## What I learned
- Calling the OpenAI API from Python
- Prompt engineering to get structured, consistent output
- Handling file I/O in Python
- Managing API keys securely using environment variables
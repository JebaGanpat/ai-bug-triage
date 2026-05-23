from openai import OpenAI
from datetime import datetime

# Create the client - reads the API key from the environment variable
client = OpenAI()

# This is the system prompt - the AI's job description
SYSTEM_PROMPT = """
You are a senior QA engineer triaging software bugs.
When given a bug report, respond with exactly this structure:

SEVERITY: [Critical / High / Medium / Low]
ROOT CAUSE: [one sentence describing the likely cause]
INVESTIGATION STEPS:
1. [first step]
2. [second step]
3. [third step]
"""

def triage_bug(bug_report):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": bug_report}            
        ]
    )
    return response.choices[0].message.content

# Main program
print("=== AI Bug Triage Assistant ===")
print("Enter bug ID (e.g. BUG-123):")
bug_id = input().strip().replace(" ", "-").upper()
print("Paste your bug report below. Please Enter twice when done. \n")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

bug_report = "\n".join(lines)

print("\nAnalysing...\n")
result = triage_bug(bug_report)
print(result)

filename = f"triage_{bug_id}.txt"

with open(filename, "a") as f:
    f.write(f"\n{'='*50}\n")
    f.write(f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
    f.write(f"\n{'='*50}\n")
    f.write("BUG REPORT:\n")
    f.write(bug_report)
    f.write("\n\nTRIAGE RESULT:\n")
    f.write(result)
    f.write("\n")

print(f"\nSaved to {filename}")
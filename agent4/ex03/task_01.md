# Job Application Assistant

## Task Name
Job Application Assistant

## Context
I apply to jobs regularly, and every application needs a cover letter and an email adapted to that specific job. Writing them from scratch each time takes a long time, and I often forget to connect my real skills to what the job actually asks for.

## Input
- Job description: read from the file job_description.txt (I paste the text of the posting there before each run).
- Company name and job title: typed in the terminal.
- My professional information (education, skills, projects, training, languages): read automatically from my_profile.txt.

## Expected Output
Plain text in English (or in the language of the job description), in exactly four blocks, in this order. Each block starts with its label alone on its own line:
1. COVER LETTER: starts with "Dear Hiring Team,", 3 short paragraphs, maximum 250 words, professional and warm tone, ends with "Sincerely," and my name taken from my_profile.txt.
2. APPLICATION EMAIL: one line "Subject: ..." then a body of maximum 120 words that mentions that my CV and cover letter are attached.
3. KEY SKILLS REQUIRED: the 4 to 6 most important skills requested by the job, one per line, each starting with "- ".
4. MATCH: one line "Level: Strong, Medium or Low" with a one-sentence reason, then one line "Matched: ..." and one line "Gaps: ..." listing the skills from the job that are or are not in my profile.

## Constraints
- Use only facts written in my_profile.txt and in the job description. Never invent experience, employers, degrees, years, numbers, projects or tools.
- My profile lists no professional work experience, so never claim years of work experience or employers. Rely on my education, projects, training and certifications.
- Describe my English only with the level written in my profile (B2). Never call it fluent or native.
- If the job asks for something that is not in my profile, do not claim it: list it under Gaps, and in the letter rely on my real, related strengths without lying.
- Never claim, in the letter or in the email, any skill, experience or ability that is listed under Gaps. Do not copy the job's responsibilities as if I had already done them. For a gap, either say nothing about it in the letter or say honestly that I am eager to learn it.
- Do not use the words "expertise", "expert", "proficient", "extensive" or "strong experience" unless my profile uses them, and do not add personal qualities that are not in my profile.
- Matched and Gaps must be consistent: a skill cannot appear in both. When my profile supports a skill only through training or coursework (for example cloud: Azure and AWS courses), it goes under Matched with a mention that it comes from training; only the part that is really missing is listed as a gap.
- Level: Strong only if my profile covers every programming language, framework and tool that the job explicitly names as required; Medium if the core skills match but at least one explicitly required language or tool is missing; Low if most of the core skills are missing.
- A skill goes under Matched only if my profile names it, or names a project or course that clearly involves it. Do not infer skills such as data cleaning, feature engineering, preprocessing, APIs or deployment from project titles.
- When the letter describes a project, use only what my profile says about it. Never say that a project used a tool the profile does not link to it, and never say what a project "required".
- KEY SKILLS REQUIRED must include every programming language or technology that the job explicitly names as required, then the most important other skills, 4 to 6 lines in total.
- In MATCH, refer to "my profile" or "my background", never to "the candidate".
- Mention the company name and the job title, and refer to at least 2 specific requirements of the job. Do not copy sentences from the job description.
- Do not give a percentage for the match.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes, explanations or any text outside the four blocks.
- If the job description or my profile is missing, the tool must print a clear error and must not call the AI.

## Example
**Input:**
Company: Nova Labs. Job title: Junior AI Engineer.
Job description (sample): "We are looking for a junior AI engineer to build and improve machine learning models. Required: Python, PyTorch, SQL, Git, experience deploying models to production. Nice to have: Azure, Streamlit, audio or NLP experience."
My profile: the content of my_profile.txt (Huda Abu Safa, Data Science and AI graduate, PyTorch, Python, SQL, Git, Azure AI Services, Streamlit, Infant Cry Classification project with audio).

**Ideal output (shortened):**
COVER LETTER
Dear Hiring Team,
I am writing to apply for the Junior AI Engineer position at Nova Labs. During my studies in Data Science and Artificial Intelligence at Yarmouk University, I built an Infant Cry Classification System that classifies baby cries from raw audio using PyTorch, Librosa and an M5 CNN, with a Streamlit interface. ...
Sincerely,
Huda Abu Safa
APPLICATION EMAIL
Subject: Application for Junior AI Engineer - Huda Abu Safa
...
KEY SKILLS REQUIRED
- Python
- PyTorch
- SQL
- Git
- Deploying models to production
MATCH
Level: Strong. Most required skills appear in my profile, and the project experience is close to the job.
Matched: Python, PyTorch, SQL, Git, Azure, Streamlit, audio
Gaps: experience deploying models to production

---
## Tool 01

**Prompt used to generate tool_01.py:**
I need a complete Python 3 script named tool_01.py for a Windows machine, using only the Python standard library (no pip installs).

PURPOSE
The tool is a "Job Application Assistant". It reads a job description and my professional profile, calls an AI model through the Groq API, and writes the result into a dashboard HTML page. The full specification is in SPECIFICATION below (it is my task_01.md file). Follow it exactly: the four output blocks, the limits and the constraints. Put the rules of the Constraints section inside a SYSTEM_PROMPT variable.

INPUTS
- job_description.txt in the same folder as the script: the text of the job posting.
- my_profile.txt in the same folder as the script: my professional information.
- The company name and the job title, typed in the terminal with input().
Always build file paths from the script's own folder (os.path.dirname(os.path.abspath(__file__))), never from the current working directory.
If one of the two files is missing or empty, or if the company or the title is empty, print a clear error message and exit BEFORE calling the AI.

AI CALL
Base the script on TEMPLATE below: keep load_env(), get_api_key(), call_ai() and their error handling unchanged, with GROQ_MODEL = "openai/gpt-oss-120b", TEMPERATURE = 0.4 and MAX_TOKENS = 3500 (this model spends tokens on reasoning, so a low limit returns an empty answer). If the AI returns an empty text, print an error that suggests increasing MAX_TOKENS and exit without touching the dashboard.
The user prompt must contain the company, the title, the job description and my profile, clearly separated by headers, and must say to use only facts present in them.
Print the final prompt length in characters before the call (for debugging).

OUTPUT IN THE BROWSER
Keep inject_into_dashboard() from the template with TOOL_SECTION = "TOOL_01_OUTPUT", and change it as follows: (1) the path of dashboard/index.html is built from the script's folder; (2) the AI text is escaped with html.escape() before it is written in the HTML; (3) re.sub uses a function as the replacement (lambda m: replacement) so that backslashes in the text cannot break it; (4) a line that is exactly COVER LETTER, APPLICATION EMAIL, KEY SKILLS REQUIRED or MATCH is written as <p><strong>LABEL</strong></p>, and every other non-empty line as <p>...</p>. Also print the result in the terminal.

ROBUSTNESS (Windows)
- At the top of the script, call sys.stdout.reconfigure(encoding="utf-8", errors="replace") inside a try/except, because the AI text can contain characters such as non-breaking hyphens that crash printing on some Windows terminals.
- Read job_description.txt and my_profile.txt with encoding="utf-8-sig" (files created in Notepad can start with a hidden BOM character).
- In call_ai(), change timeout=30 to timeout=60 (the only change allowed in that function), because this model can be slow.
- When detecting the four labels in the injection step, ignore surrounding spaces, letter case and an optional trailing colon (for example "COVER LETTER:" counts as the label COVER LETTER).

CODE STYLE
Section headers like the template, short comments, no external libraries. Give me the complete file in one code block.

SPECIFICATION (my task_01.md):
# Job Application Assistant

## Task Name
Job Application Assistant

## Context
I apply to jobs regularly, and every application needs a cover letter and an email adapted to that specific job. Writing them from scratch each time takes a long time, and I often forget to connect my real skills to what the job actually asks for.

## Input
- Job description: read from the file job_description.txt (I paste the text of the posting there before each run).
- Company name and job title: typed in the terminal.
- My professional information (education, skills, projects, training, languages): read automatically from my_profile.txt.

## Expected Output
Plain text in English (or in the language of the job description), in exactly four blocks, in this order. Each block starts with its label alone on its own line:
1. COVER LETTER: starts with "Dear Hiring Team,", 3 short paragraphs, maximum 250 words, professional and warm tone, ends with "Sincerely," and my name taken from my_profile.txt.
2. APPLICATION EMAIL: one line "Subject: ..." then a body of maximum 120 words that mentions that my CV and cover letter are attached.
3. KEY SKILLS REQUIRED: the 4 to 6 most important skills requested by the job, one per line, each starting with "- ".
4. MATCH: one line "Level: Strong, Medium or Low" with a one-sentence reason, then one line "Matched: ..." and one line "Gaps: ..." listing the skills from the job that are or are not in my profile.

## Constraints
- Use only facts written in my_profile.txt and in the job description. Never invent experience, employers, degrees, years, numbers, projects or tools.
- My profile lists no professional work experience, so never claim years of work experience or employers. Rely on my education, projects, training and certifications.
- Describe my English only with the level written in my profile (B2). Never call it fluent or native.
- If the job asks for something that is not in my profile, do not claim it: list it under Gaps, and in the letter rely on my real, related strengths without lying.
- Mention the company name and the job title, and refer to at least 2 specific requirements of the job. Do not copy sentences from the job description.
- Do not give a percentage for the match.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes, explanations or any text outside the four blocks.
- If the job description or my profile is missing, the tool must print a clear error and must not call the AI.

## Example
**Input:**
Company: Nova Labs. Job title: Junior AI Engineer.
Job description (sample): "We are looking for a junior AI engineer to build and improve machine learning models. Required: Python, PyTorch, SQL, Git, experience deploying models to production. Nice to have: Azure, Streamlit, audio or NLP experience."
My profile: the content of my_profile.txt (Huda Abu Safa, Data Science and AI graduate, PyTorch, Python, SQL, Git, Azure AI Services, Streamlit, Infant Cry Classification project with audio).

**Ideal output (shortened):**
COVER LETTER
Dear Hiring Team,
I am writing to apply for the Junior AI Engineer position at Nova Labs. During my studies in Data Science and Artificial Intelligence at Yarmouk University, I built an Infant Cry Classification System that classifies baby cries from raw audio using PyTorch, Librosa and an M5 CNN, with a Streamlit interface. ...
Sincerely,
Huda Abu Safa
APPLICATION EMAIL
Subject: Application for Junior AI Engineer - Huda Abu Safa
...
KEY SKILLS REQUIRED
- Python
- PyTorch
- SQL
- Git
- Deploying models to production
MATCH
Level: Strong. Most required skills appear in my profile, and the project experience is close to the job.
Matched: Python, PyTorch, SQL, Git, Azure, Streamlit, audio
Gaps: experience deploying models to production

TEMPLATE (tool_template.py):
"""
tool_template.py
----------------
Template for Agentic 4x0 - Make It Yours

Use this file as a reference when asking your AI to generate your tools.
You can paste this into a chat and say:
"Based on this template, write a Python script that does [describe your task]."

Do not submit this file. It is a starting point, not a tool itself.
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"
TEMPERATURE    = 0.5
MAX_TOKENS     = 600

HTML_OUTPUT_FILE = "dashboard/index.html"

# Match the markers in your dashboard card.
# For tool_01.py use "TOOL_01_OUTPUT", for tool_02.py use "TOOL_02_OUTPUT".
TOOL_SECTION = "TOOL_01_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag   = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print(f"  Make sure the dashboard/ folder is in the same folder as your tool script.")
        print()
        sys.exit(1)
    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html = f.read()
    if start_tag not in html:
        print()
        print(f"  [ERROR] Marker '{start_tag}' not found in {HTML_OUTPUT_FILE}.")
        print(f"  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)
    formatted = "\n".join(
        f"        <p>{line.strip()}</p>" if line.strip() else ""
        for line in content.split("\n")
    ).strip()
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        replacement,
        html,
        flags=re.DOTALL,
    )
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
[Define who the AI is and what rules it follows for your specific task.]
"""

# ============================================================
# Get input from the user (adapt to your task)
# Example: user_input = input("Enter your content: ")
# For multi-line input, see the get_multiline_input example below.
# ============================================================

# def get_multiline_input(prompt: str) -> str:
#     print(f"  {prompt}")
#     print("  (Press Enter twice when done.)\n")
#     lines = []
#     prev_empty = False
#     while True:
#         try:
#             line = input()
#             if line == "" and prev_empty:
#                 break
#             prev_empty = (line == "")
#             lines.append(line)
#         except EOFError:
#             break
#     return "\n".join(lines).strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    # Replace this with your actual input collection:
    user_input = input("Enter your input: ").strip()

    user_prompt = f"""
[Describe what you want the AI to do with your input.]

Input:
{user_input}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    inject_into_dashboard(result)


Follow-up prompt 1 (content fix, sent in the same chat after the first run):
The script works, thank you. The content of its output has problems. Please fix them by changing ONLY the SYSTEM_PROMPT and the user prompt text (no other code):
1. The cover letter claims abilities that the MATCH block lists under Gaps. Example: it says my Azure training "equips me to support deployment and monitoring of AI solutions in production environments" while MATCH lists model deployment and monitoring as a gap.
2. It adds qualities and tasks that are not in my profile ("collaborative mindset", "passion", "documenting models"), and the email says "Python and PyTorch expertise".
3. Gaps is not consistent with my profile: it lists "cloud services exposure" as a gap although I have Azure and AWS training. Only the production side (deployment, monitoring, Docker) is missing.
Add these rules to the SYSTEM_PROMPT: (the three rules about not claiming gaps, forbidden words and personal qualities, and Matched/Gaps consistency).

Follow-up prompt 2 (content fix):
Good progress, the contradiction is fixed. Three issues remain in the output. Please fix them by changing ONLY the SYSTEM_PROMPT and the user prompt text (no other code):
1. Level is too high: it says "Strong" although the Gaps list has 5 items and .NET is explicitly required by the job.
2. The letter says my projects "required data cleaning, feature engineering" and used "Python, SQL, and PyTorch". My profile does not say that: it only says what each project does.
3. KEY SKILLS REQUIRED does not include .NET, although the job names it as required and it appears under Gaps.
Add these rules to the SYSTEM_PROMPT: (the rules about Level, Matched only from the profile, describing projects only with the profile's words, KEY SKILLS including the required technologies, and no "the candidate" in MATCH).

**What you had to fix and how many iterations it took:**
The code worked on the first run with no technical fix (0 code iterations), because the first prompt already included the Windows robustness rules (UTF-8 output, BOM-safe file reading, a longer timeout, tolerant label detection), the reasoning-model token limit and the safe HTML injection. The content needed 2 improvement iterations: in the first run the letter claimed deployment and monitoring experience that the MATCH block listed as a gap and added qualities that are not in my profile; in the second run the level was too high and the letter copied the job's requirements as if my projects had required them. Known remaining flaws in the final output: it lists TensorFlow, scikit-learn and Hugging Face as gaps although the job asks for at least one of them, it links SQL to my projects, two KEY SKILLS lines contain several skills, and it does not address the job location. I documented them instead of running the tool again.

**Why this tool is useful for you specifically (2 sentences):**
I am a recent graduate applying to AI jobs, and every posting asks for a different mix of skills, so writing a cover letter and an email each time takes long and tends to sound generic. The tool builds the first draft from my real profile and also tells me honestly which required skills I do not have yet, so I can decide whether to apply and what to learn.
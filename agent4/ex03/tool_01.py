"""
tool_01.py
----------
Job Application Assistant

Reads job_description.txt and my_profile.txt from the script's folder,
asks for the company name and job title, calls the Groq API to generate
a tailored application package in four blocks, prints it, and injects it
into dashboard/index.html.
"""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request

# Ensure UTF-8 output on Windows consoles without crashing on special characters
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


# ============================================================
# Configuration
# ============================================================

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.4
MAX_TOKENS  = 3500

JOB_DESCRIPTION_FILE = os.path.join(SCRIPT_DIR, "job_description.txt")
MY_PROFILE_FILE      = os.path.join(SCRIPT_DIR, "my_profile.txt")
HTML_OUTPUT_FILE     = os.path.join(SCRIPT_DIR, "dashboard", "index.html")

TOOL_SECTION = "TOOL_01_OUTPUT"

SECTION_LABELS = (
    "COVER LETTER",
    "APPLICATION EMAIL",
    "KEY SKILLS REQUIRED",
    "MATCH",
)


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
        with urllib.request.urlopen(req, timeout=60) as resp:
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
        print("  Make sure the dashboard/ folder is in the same folder as your tool script.")
        print()
        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        page_html = f.read()

    if start_tag not in page_html:
        print()
        print(f"  [ERROR] Marker '{start_tag}' not found in {HTML_OUTPUT_FILE}.")
        print("  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)

    # Format each non-empty line, highlighting the four block headers
    formatted_lines = []
    for raw_line in content.split("\n"):
        stripped = raw_line.strip()
        if not stripped:
            continue
        normalized = stripped.rstrip(":").strip().upper()
        if normalized in SECTION_LABELS:
            formatted_lines.append(f"        <p><strong>{html.escape(normalized)}</strong></p>")
        else:
            formatted_lines.append(f"        <p>{html.escape(stripped)}</p>")

    formatted = "\n".join(formatted_lines).strip()
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"

    # Use a lambda so backslashes in the AI text are never treated as regex escapes
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        lambda m: replacement,
        page_html,
        flags=re.DOTALL,
    )

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)

    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# Helper: Read required text file
# ============================================================

def read_required_file(filepath: str, label: str) -> str:
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] Required file '{filepath}' not found ({label}).")
        print("  Make sure the file is in the same folder as tool_01.py.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8-sig") as f:
        text = f.read().strip()

    if not text:
        print()
        print(f"  [ERROR] '{filepath}' is empty ({label}).")
        print("  Add content to the file before running this tool.")
        print()
        sys.exit(1)

    return text


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
You are a precise Job Application Assistant.

Produce plain text in English (or in the language of the job description), in exactly four blocks, in this exact order. Each block must start with its label alone on its own line:

1. COVER LETTER
- Starts with "Dear Hiring Team,"
- 3 short paragraphs
- Maximum 250 words
- Professional and warm tone
- Ends with "Sincerely," followed on the next line by the candidate's name taken from my_profile.txt

2. APPLICATION EMAIL
- One line starting with "Subject: ..."
- Followed by an email body of maximum 120 words that mentions that the CV and cover letter are attached

3. KEY SKILLS REQUIRED
- Must include every programming language or technology that the job explicitly names as required, then the most important other skills, 4 to 6 lines in total, one per line, each starting with "- "

4. MATCH
- One line starting with "Level: Strong", "Level: Medium", or "Level: Low" followed by a one-sentence reason. Write the reason without the words "the candidate"; refer to "my profile" or "my background".
- Level: use Strong only if my profile covers every programming language, framework and tool that the job explicitly names as required. Use Medium if the core skills match but at least one explicitly required language or tool is missing. Use Low if most of the core skills are missing.
- One line starting with "Matched: " listing the skills from the job that are in the profile
- One line starting with "Gaps: " listing the skills from the job that are not in the profile

Strict Constraints:
- Use only facts written in my_profile.txt and in the job description. Never invent experience, employers, degrees, years, numbers, projects, tasks, or tools.
- The profile lists no professional work experience, so never claim years of work experience or employers. Rely only on education, projects, training, and certifications.
- Describe English proficiency only with the level written in the profile (B2). Never call it fluent or native.
- When the letter describes a project, use only what my profile says about it (for example: classifies baby cries from raw audio using PyTorch, Librosa, an M5 CNN and Streamlit; customer segmentation and shopping patterns using K-Means and Apriori). Never say a project used a tool that the profile does not link to it, and never say what a project "required".
- If the job asks for something that is not in the profile, do not claim it: list it under Gaps, and in the letter rely on real, related strengths without lying.
- Never claim, in the letter or in the email, any skill, experience, or ability that you list under Gaps. Do not copy the job's responsibilities as if I had already done them, and do not say that training equips me to perform a missing production task. For a gap, either say nothing about it in the letter or say honestly that I am eager to learn it.
- Do not use the words "expertise", "expert", "proficient", "extensive", or "strong experience" unless my_profile.txt explicitly uses them, and do not add personal qualities or soft traits (such as "passion" or "collaborative mindset") or undocumented activities (such as "documenting models") that are not in my_profile.txt.
- A skill goes under Matched only if my profile names it, or names a project or course that clearly involves it. Do not infer data cleaning, feature engineering, preprocessing, APIs, deployment or similar skills from project titles.
- Matched and Gaps must be consistent: a skill cannot appear in both. When my_profile.txt supports a skill only through training or coursework (for example cloud services via Azure or AWS training), put it under Matched and mention that it comes from training; only list as a gap the part that is really missing (such as production deployment, monitoring, or Docker if absent).
- Mention the company name and the job title, and refer to at least 2 specific requirements of the job. Do not copy sentences from the job description.
- Do not give a percentage for the match.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes, explanations, or any text outside the four blocks.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    # Load and validate input files before asking or calling the AI
    job_description = read_required_file(JOB_DESCRIPTION_FILE, "job description")
    my_profile      = read_required_file(MY_PROFILE_FILE, "my profile")

    company = input("  Company name: ").strip()
    if not company:
        print()
        print("  [ERROR] Company name cannot be empty.")
        print()
        sys.exit(1)

    job_title = input("  Job title: ").strip()
    if not job_title:
        print()
        print("  [ERROR] Job title cannot be empty.")
        print()
        sys.exit(1)

    user_prompt = f"""Use only facts present in the Company, Job Title, Job Description, and My Profile sections below. Do not invent skills, tasks, personal qualities, or experience outside them.

Before writing your final output, double-check that:
1. KEY SKILLS REQUIRED includes every explicitly required programming language or technology from the Job Description (4 to 6 lines total).
2. Level is Strong only if My Profile covers every explicitly required language, framework, and tool; Medium if core skills match but at least one explicitly required language or tool is missing; Low if most core skills are missing. Write the Match reason using "my profile" or "my background" (never "the candidate").
3. Matched only includes skills explicitly named in My Profile (or clearly tied to a named project or course), without inferring unstated steps like data cleaning, feature engineering, preprocessing, APIs, or deployment. Skills backed by training (such as Azure or AWS) go under Matched (noting training), and only missing parts go under Gaps with zero overlap.
4. When describing projects in the cover letter, state only what My Profile literally says each project does and which tools it uses—never say what a project "required" or attach unlinked tools.
5. Nothing listed under Gaps is claimed in the cover letter or email, and buzzwords like "expertise", "expert", "proficient", "extensive", or "strong experience" are avoided unless written in My Profile.

=== COMPANY ===
{company}

=== JOB TITLE ===
{job_title}

=== JOB DESCRIPTION ===
{job_description}

=== MY PROFILE ===
{my_profile}
"""

    print()
    print(f"  User prompt length: {len(user_prompt)} characters")
    print(f"  Total prompt length: {len(SYSTEM_PROMPT.strip()) + len(user_prompt.strip())} characters")

    result = call_ai(SYSTEM_PROMPT, user_prompt)

    if not result:
        print()
        print("  [ERROR] The AI returned an empty response.")
        print(f"  Try increasing MAX_TOKENS (currently {MAX_TOKENS}) and run again.")
        print()
        sys.exit(1)

    print(result)
    print()
    inject_into_dashboard(result)
# Professional Communication Assistant

## Task Name
Professional Communication Assistant

## Context
Many times I have an idea or a message written in a casual or unorganized way, often in Arabic, that I need to send in professional English as an email, a WhatsApp message or a LinkedIn message. Rewriting it takes time, and I want the tone and the language to be right without changing what I meant.

## Input
- The original message (Arabic or English, one or several lines): read from the file message.txt (saved as UTF-8), because typing Arabic in a Windows terminal can corrupt the letters.
- Type of message, typed in the terminal in English letters: Email, WhatsApp or LinkedIn.
- Purpose, typed in the terminal: for example job application, inquiry, follow-up, thanks, apology, request for information, or another purpose in my own words.
- Recipient name, typed in the terminal (optional: press Enter to skip).

## Expected Output
Plain text in English. Each block starts with its label alone on its own line, and the content follows on the next lines:
1. SUBJECT: only for an Email. Maximum 10 words.
2. MESSAGE:
   - Email: a greeting, 2 to 4 short paragraphs, and "Best regards," as the sign-off, without a name.
   - WhatsApp: one short, friendly and professional message, maximum 60 words, no subject.
   - LinkedIn: one direct and polite message, maximum 70 words, no subject.
3. SHORT VERSION: only for an Email. A version of 2 to 3 lines, maximum 40 words. WhatsApp and LinkedIn have no short version because they are already short.

## Constraints
- Keep the original meaning and intention exactly. Never add information that is not in my message or in the purpose (no names, dates, numbers, reasons, promises or requests).
- Match the tone to the purpose (an apology stays an apology, a follow-up stays polite and direct), without exaggerated flattery.
- If a recipient name is given, greet with it. If not, greet with "Hello," and never invent a name.
- Write names of people and companies in standard English letters; keep a name exactly as written if it is already in English.
- Do not translate or quote my original message, and do not explain what you changed.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes or any text outside the blocks above.
- If message.txt is missing or empty, if the type is not Email, WhatsApp or LinkedIn, or if the purpose is empty, the tool must print a clear error and must not call the AI.

## Example
**Input:**
message.txt: "مرحبا، أنا قدمت على وظيفة مهندسة ذكاء اصطناعي بشركة Lamdax قبل أسبوعين وما وصلني رد، بدي أسأل إذا في تحديث على طلبي"
Type: Email
Purpose: follow-up
Recipient name: (skipped)

**Ideal output:**
SUBJECT
Following Up on My AI Engineer Application
MESSAGE
Hello,
I applied for the AI Engineer position at Lamdax two weeks ago and wanted to follow up on my application.
Is there any update you could share with me?
Thank you for your time.
Best regards,
SHORT VERSION
I applied for the AI Engineer position at Lamdax two weeks ago. Is there any update on my application?

---
## Tool 02

**Prompt used to generate tool_02.py:**
I need a complete Python 3 script named tool_02.py for a Windows machine, using only the Python standard library (no pip installs).

PURPOSE
The tool is a "Professional Communication Assistant". It reads a casual message (often in Arabic) from a file, asks me for the type and purpose of the message, calls an AI model through the Groq API, and writes the professional English result into a dashboard HTML page. The full specification is in SPECIFICATION below (it is my task_02.md file). Follow it exactly: the blocks, the limits and the constraints. Put the rules of the Constraints section inside a SYSTEM_PROMPT variable.

BASE
Start from WORKING_SCRIPT below, which is my tool_01.py and already works. Keep load_env(), get_api_key(), call_ai(), the Windows robustness lines (UTF-8 stdout, utf-8-sig file reading, timeout=60) and inject_into_dashboard() unchanged, except: TOOL_SECTION = "TOOL_02_OUTPUT", and the labels written in bold are exactly SUBJECT, MESSAGE and SHORT VERSION (same tolerant detection: ignore spaces, letter case and a trailing colon). Remove everything that belongs to the job application (its inputs, prompts, labels and checks) and replace it with the logic below.

INPUTS
- message.txt in the same folder as the script, read with encoding="utf-8-sig": the original message (Arabic or English, several lines allowed).
- In the terminal, with input(): the type (Email, WhatsApp or LinkedIn, accepted in any letter case), the purpose, and the recipient name (optional, Enter to skip).
Always build file paths from the script's own folder, never from the current working directory.
If message.txt is missing or empty, if the type is not one of the three, or if the purpose is empty, print a clear error and exit BEFORE calling the AI.
The user prompt must contain the type, the purpose, the recipient name (or "not given") and the original message, clearly separated by headers, and must say to use only what is in them.

OUTPUT CHECK
After the AI answers, verify the format: for Email the text must contain the labels SUBJECT, MESSAGE and SHORT VERSION; for WhatsApp and LinkedIn it must contain MESSAGE and must not contain SUBJECT or SHORT VERSION. If the format is wrong, print "[WARNING] The output does not follow the expected format." but still show the result and inject it. If the AI returns an empty text, print an error that suggests increasing MAX_TOKENS and exit without touching the dashboard. Print the result in the terminal as well.

CODE STYLE
Section headers like the working script, short comments, no external libraries. Give me the complete file in one code block.

SPECIFICATION (my task_02.md):
# Professional Communication Assistant

## Task Name
Professional Communication Assistant

## Context
Many times I have an idea or a message written in a casual or unorganized way, often in Arabic, that I need to send in professional English as an email, a WhatsApp message or a LinkedIn message. Rewriting it takes time, and I want the tone and the language to be right without changing what I meant.

## Input
- The original message (Arabic or English, one or several lines): read from the file message.txt (saved as UTF-8), because typing Arabic in a Windows terminal can corrupt the letters.
- Type of message, typed in the terminal in English letters: Email, WhatsApp or LinkedIn.
- Purpose, typed in the terminal: for example job application, inquiry, follow-up, thanks, apology, request for information, or another purpose in my own words.
- Recipient name, typed in the terminal (optional: press Enter to skip).

## Expected Output
Plain text in English. Each block starts with its label alone on its own line, and the content follows on the next lines:
1. SUBJECT: only for an Email. Maximum 10 words.
2. MESSAGE:
   - Email: a greeting, 2 to 4 short paragraphs, and "Best regards," as the sign-off, without a name.
   - WhatsApp: one short, friendly and professional message, maximum 60 words, no subject.
   - LinkedIn: one direct and polite message, maximum 70 words, no subject.
3. SHORT VERSION: only for an Email. A version of 2 to 3 lines, maximum 40 words. WhatsApp and LinkedIn have no short version because they are already short.

## Constraints
- Keep the original meaning and intention exactly. Never add information that is not in my message or in the purpose (no names, dates, numbers, reasons, promises or requests).
- Match the tone to the purpose (an apology stays an apology, a follow-up stays polite and direct), without exaggerated flattery.
- If a recipient name is given, greet with it. If not, greet with "Hello," and never invent a name.
- Write names of people and companies in standard English letters; keep a name exactly as written if it is already in English.
- Do not translate or quote my original message, and do not explain what you changed.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes or any text outside the blocks above.
- If message.txt is missing or empty, if the type is not Email, WhatsApp or LinkedIn, or if the purpose is empty, the tool must print a clear error and must not call the AI.

## Example
**Input:**
message.txt: "مرحبا، أنا قدمت على وظيفة مهندسة ذكاء اصطناعي بشركة Lamdax قبل أسبوعين وما وصلني رد، بدي أسأل إذا في تحديث على طلبي"
Type: Email
Purpose: follow-up
Recipient name: (skipped)

**Ideal output:**
SUBJECT
Following Up on My AI Engineer Application
MESSAGE
Hello,
I applied for the AI Engineer position at Lamdax two weeks ago and wanted to follow up on my application.
Is there any update you could share with me?
Thank you for your time.
Best regards,
SHORT VERSION
I applied for the AI Engineer position at Lamdax two weeks ago. Is there any update on my application?

WORKING_SCRIPT (my tool_01.py):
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


**How this prompt differed from the one you wrote in Exercise 01 and why:**
- Base: in Exercise 01 I gave the AI the empty template, so I had to describe the Windows problems and the safe HTML injection myself. This time I gave it my working tool_01.py as the base, so everything I had already fixed (UTF-8 output, BOM-safe file reading, longer timeout, escaped HTML, tolerant label detection) came ready, and the AI only had to replace the logic of the task.
- Input design: because I had seen that Arabic typed in a Windows terminal can be corrupted, the Arabic message is read from message.txt (UTF-8) and only short English values (type, purpose, recipient) are typed in the terminal.
- Validation: the prompt asks the script to check the type, the purpose and the file before calling the API, so a wrong input never uses one of my daily requests.
- Output check: I added a coded check that the labels match the message type (an Email has SUBJECT, MESSAGE and SHORT VERSION, WhatsApp and LinkedIn do not), so a wrong format is detected by the script and not only by my eyes.
- Rules: the "never add information" constraints were written in the specification from the start, because Tool 01 only reached honest output after two content fixes.

**How this tool complements the first one in your daily life (2 sentences):**
Tool 01 prepares a complete application (cover letter, email and an honest match report) for a specific job, and Tool 02 handles all the other messages around it, like follow-ups, thanks and inquiries, turning my casual Arabic into professional English. Together they cover the whole application cycle: applying with Tool 01, then following up and staying in touch with Tool 02.
Iterations: the code worked on the first run (0 fixes). I also tested the WhatsApp type: the output had only the MESSAGE block and no warning.

---
## Dashboard
**The prompt used to generate the dashboard design:**
I need a complete personal dashboard for a local machine: two files, dashboard/index.html and dashboard/style.css. Plain HTML and CSS only: no JavaScript, no external libraries, no web fonts, no images from the internet (the page must work offline).

CONTENT
1. Header: small label "Huda Abu Safa" above a large title "My AI Toolkit", then this tagline: "Two AI tools that turn my CV and my casual Arabic into job applications and professional English messages."
2. Section "My SKILLS.md Collection": 6 cards in a grid (3 per row on desktop, 1 on mobile). Each card has a name and one line of description:
   - Journalist: "Lina Haddad, a football journalist persona with an analytical and energetic voice."
   - HR Recruiter: "Candidate cards in a fixed format that never invent data, even for empty profiles."
   - Communications: "Job postings that combine a journalist's voice with HR structure, in English and Arabic."
   - Sales: "Personalized outreach emails built from client data, with a rule for outdated data."
   - Job Application Assistant: "My tool 01: a cover letter, an email and an honest skills match for a job."
   - Professional Communication Assistant: "My tool 02: my casual Arabic or English turned into professional English messages."
   The last two cards must look slightly different (a highlighted border or a "My tools" badge) so the reader sees they are the personal ones.
3. Section "My Tools": two tool cards side by side on desktop, stacked on mobile.
   - Card 1, id="tool-01": badge "Tool 01", name "Job Application Assistant", description "Reads a job description and my profile, then writes a cover letter, an application email, the key skills required and an honest match level."
   - Card 2, id="tool-02": badge "Tool 02", name "Professional Communication Assistant", description "Turns a casual message, often in Arabic, into a professional English email, WhatsApp or LinkedIn message."
   Each card has an output area (a div with class "tool-output") that contains these exact lines, with nothing else inside the markers:
   In card 1:
   <!-- TOOL_01_OUTPUT_START -->
   <p class="empty-state">Run tool_01.py to see output here.</p>
   <!-- TOOL_01_OUTPUT_END -->
   In card 2:
   <!-- TOOL_02_OUTPUT_START -->
   <p class="empty-state">Run tool_02.py to see output here.</p>
   <!-- TOOL_02_OUTPUT_END -->
   Use exactly these marker strings, with two normal hyphens, spaces as shown, and each marker on its own line. My Python tools find them and replace what is between them, so they must stay in the HTML.
4. Footer: "Agentic 4x0 — Make It Yours — Discovery Piscine AI".

OUTPUT STYLING
My tools write the result inside .tool-output as plain <p> lines, and the section labels as <p><strong>LABEL</strong></p> (for example COVER LETTER, MATCH, SUBJECT, MESSAGE). Style .tool-output p with comfortable reading size and line height, make the <strong> labels look like small uppercase section labels with an accent color, and give .tool-output a maximum height of about 420px with vertical scrolling (overflow-y: auto) because the cover letter is long. The .empty-state paragraph should look soft and italic.

DESIGN
Keep the feel of the base files below: a deep indigo accent (#2d3a8c), a very light background, white cards with a thin border and a 4px accent top border, serif title (Georgia) and sans-serif body, generous spacing, subtle hover shadow on cards, a clean and calm style. It must be responsive (mobile under 700px) and readable. Also add print-friendly styles (hide nothing important, no dark backgrounds).

Reuse the class names of the base files where they exist (site-header, header-inner, your-name, dashboard-title, tagline, container, section-title, skills-grid, tool-card, tool-header, tool-number, tool-name, tool-description, tool-output, empty-state, site-footer). For the SKILLS cards use new classes (skill-card, skill-name, skill-desc, skill-mine).

Give me the two files in two separate code blocks, labeled with their file names.

BASE index.html:
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My AI Toolkit</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <!-- ============================================================
         This is the base structure of your personal dashboard.
         You will ask your AI to redesign and populate this page
         in Exercise 03. The placeholders below will be replaced
         by your tool outputs when you run tool_01.py and tool_02.py.
    ============================================================ -->

    <header class="site-header">
        <div class="header-inner">
            <p class="your-name">[Your name here]</p>
            <h1 class="dashboard-title">My AI Toolkit</h1>
            <p class="tagline">[One sentence describing what your toolkit does for you]</p>
        </div>
    </header>

    <main class="container">

        <!-- SKILLS.md Collection -->
        <section class="skills-section">
            <h2 class="section-title">My SKILLS.md Collection</h2>
            <div class="skills-grid">
                <div class="skill-tag">Journalist</div>
                <div class="skill-tag">HR Recruiter</div>
                <div class="skill-tag">Communications</div>
                <div class="skill-tag">Sales</div>
                <div class="skill-tag">[Your task 1]</div>
                <div class="skill-tag">[Your task 2]</div>
            </div>
        </section>

        <!-- Tool Cards -->
        <section class="tools-section">
            <h2 class="section-title">My Tools</h2>
            <div class="tools-grid">

                <div class="tool-card" id="tool-01">
                    <div class="tool-header">
                        <span class="tool-number">Tool 01</span>
                        <h3 class="tool-name">[Your tool 1 name]</h3>
                    </div>
                    <p class="tool-description">[Short description of what this tool does]</p>
                    <div class="tool-output">
                        <!-- TOOL_01_OUTPUT_START -->
                        <p class="empty-state">Run tool_01.py to see output here.</p>
                        <!-- TOOL_01_OUTPUT_END -->
                    </div>
                </div>

                <div class="tool-card" id="tool-02">
                    <div class="tool-header">
                        <span class="tool-number">Tool 02</span>
                        <h3 class="tool-name">[Your tool 2 name]</h3>
                    </div>
                    <p class="tool-description">[Short description of what this tool does]</p>
                    <div class="tool-output">
                        <!-- TOOL_02_OUTPUT_START -->
        <p><strong>MESSAGE</strong></p>
        <p>Hello, I applied for the AI Engineer position at Lamdax two weeks ago and haven&#x27;t heard back. Could you please let me know if there is any update on my application?</p>
        <!-- TOOL_02_OUTPUT_END -->
                    </div>
                </div>

            </div>
        </section>

    </main>

    <footer class="site-footer">
        <p>Agentic 4x0 &mdash; Make It Yours &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>


BASE style.css:
/* ============================================================
   Base dashboard styles for Agentic 4x0 - Make It Yours
   You will ask your AI to redesign this in Exercise 03.
   ============================================================ */

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    --font-serif:  Georgia, "Times New Roman", Times, serif;
    --font-sans:   "Helvetica Neue", Helvetica, Arial, sans-serif;
    --color-ink:       #1a1a1a;
    --color-ink-light: #666;
    --color-rule:      #e0e0e0;
    --color-accent:    #2d3a8c;
    --color-soft:      #eef0fa;
    --color-bg:        #f5f6fb;
    --color-card:      #ffffff;
    --space-sm: .8rem; --space-md: 1.6rem; --space-lg: 3.2rem;
    --max-width: 1000px;
}

html { font-size: 16px; }
body {
    background: var(--color-bg); color: var(--color-ink);
    font-family: var(--font-sans); line-height: 1.65;
    min-height: 100vh; display: flex; flex-direction: column;
}

.site-header {
    background: var(--color-accent); color: #fff;
    padding: var(--space-lg) var(--space-md); text-align: center;
}
.header-inner { max-width: var(--max-width); margin: 0 auto; }
.your-name {
    font-size: .7rem; font-weight: 700; letter-spacing: .15em;
    text-transform: uppercase; opacity: .7; margin-bottom: .4rem;
}
.dashboard-title {
    font-family: var(--font-serif); font-size: 2.6rem;
    font-weight: 700; letter-spacing: -.02em; margin-bottom: .4rem;
}
.tagline { font-size: .9rem; opacity: .75; font-style: italic; }

.container {
    flex: 1; max-width: var(--max-width);
    margin: var(--space-lg) auto; padding: 0 var(--space-md);
    width: 100%; display: flex; flex-direction: column; gap: var(--space-lg);
}

.section-title {
    font-size: 1.1rem; font-weight: 700; color: var(--color-accent);
    margin-bottom: var(--space-md); padding-bottom: .4rem;
    border-bottom: 2px solid var(--color-accent);
}

.skills-grid {
    display: flex; flex-wrap: wrap; gap: var(--space-sm);
}
.skill-tag {
    background: var(--color-soft); color: var(--color-accent);
    font-size: .8rem; font-weight: 600; padding: .3rem .8rem;
    border-radius: 4px; border: 1px solid var(--color-accent);
}

.tools-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(420px, 1fr));
    gap: var(--space-md);
}
.tool-card {
    background: var(--color-card); border: 1px solid var(--color-rule);
    border-top: 4px solid var(--color-accent); padding: var(--space-md);
}
.tool-header { display: flex; align-items: center; gap: var(--space-sm); margin-bottom: var(--space-sm); }
.tool-number {
    font-size: .65rem; font-weight: 700; letter-spacing: .1em;
    text-transform: uppercase; color: var(--color-accent);
    background: var(--color-soft); padding: 2px 8px;
}
.tool-name { font-size: 1rem; font-weight: 700; }
.tool-description { font-size: .85rem; color: var(--color-ink-light); margin-bottom: var(--space-md); }
.tool-output { border-top: 1px solid var(--color-rule); padding-top: var(--space-sm); }
.tool-output p { font-size: .9rem; line-height: 1.75; margin-bottom: var(--space-sm); }
.tool-output p:last-child { margin-bottom: 0; }
.empty-state { color: var(--color-ink-light); font-style: italic; font-size: .85rem; }

.site-footer {
    text-align: center; padding: var(--space-md);
    border-top: 1px solid var(--color-rule);
    font-size: .7rem; color: var(--color-ink-light);
}

@media (max-width: 600px) {
    .dashboard-title { font-size: 1.8rem; }
    .tools-grid { grid-template-columns: 1fr; }
}

**Final reflection:**
This week I started with simple prompts and ended with two tools that I will really use. I built a journalist persona, an HR candidate format, a combined job posting voice and a sales outreach system, and in each project the biggest lesson was the same: the AI follows exactly what I write, so vague instructions give invented or generic results. What surprised me most was that my first tool worked technically on the first run but its content still needed two corrections, because it copied the job's requirements as if I had already done them and exaggerated my skills. That showed me that checking the output against my real profile is as important as writing the code. I also learned that the same pattern is behind everything: a specification (my SKILLS.md files), real data (my profile and my messages), a script that calls the AI, and a result I can use, which is what people call an agent. Going forward I will use the Job Application Assistant for every application I send, and the Professional Communication Assistant for follow-ups and messages in English.
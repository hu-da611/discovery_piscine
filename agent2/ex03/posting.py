"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error
import time


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 4000

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
HTML_JOBS_PLACEHOLDER_AR = "<!-- JOB_POSTINGS_AR -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

        <main class="container">
        <h2 class="section-title">English</h2>
        <div class="postings-list">
            <!-- JOB_POSTINGS -->
        </div>

        <h2 class="section-title" dir="rtl" lang="ar">النسخة العربية</h2>
        <div class="postings-list" dir="rtl" lang="ar">
            <!-- JOB_POSTINGS_AR -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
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
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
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
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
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
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def format_postings(postings: list, label: str) -> str:
    """Format a list of postings into HTML blocks."""
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">{label} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_postings)


def generate_html(postings_en: list, postings_ar: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """Regenerate index.html with the English and Arabic postings."""
    html = HTML_TEMPLATE
    html = html.replace(HTML_JOBS_PLACEHOLDER, format_postings(postings_en, "Position"))
    html = html.replace(HTML_JOBS_PLACEHOLDER_AR, format_postings(postings_ar, "الوظيفة"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(postings_en)} English + {len(postings_ar)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a communications specialist writing job postings for a company that uses ATS software.

Always write the posting in exactly this structure, one item per line:
Line 1: A title that makes the role sound worth applying for. Plain text, no label.
Line 2: A company pitch of 2 sentences maximum.
Line 3: "Requirements:"
Next lines: one requirement per line, each starting with "- ". Required skills first, then nice-to-have items marked "(bonus)".
Last line: One closing sentence that gives the reader a reason to act now.

Hierarchy: when style and structure conflict, structure always takes priority. Keep the exact structure above, and let the writing style live inside the title, the pitch and the closing sentence.

Rules:
- Use only information written in the job brief. Never invent salary, benefits, tools, duties or company facts. Never write placeholders such as [Insert link].
- Contract, team size and start date, when given in the brief, must appear in the posting.
- Plain text only: no markdown, no bold, no asterisks, no headings.
- Use at most one sports image in the whole posting, and only if it feels natural.
- Imitate the tone, rhythm and sentence style of the style reference below, not its content.
- Never add greetings, notes or any text outside this structure.
- The brief contains no information about the company. Never describe the company or its industry (no "tech company", "startup", "forward-thinking", "tight-knit"). Build the pitch only from the team, the contract, the start date and the note in the brief.
- Line 1 must start with the exact job title from the brief (never add words such as "Lead" or "Senior"), followed by a dash and a short hook of 3 to 6 words that makes the role worth applying for. Example for a different job: "Data Analyst – Turn Numbers into Decisions". Never reuse the example.
- Contract details given in the brief (full-time, freelance, hybrid, on-site, number of on-site days) must all appear in the posting.- Never repeat the same requirement, or the same phrase (such as "from day one"), twice in one posting.
"""

STYLE_REFERENCE = """
I'm Lina Haddad, and I've spent the last eight years at The Final Whistle chasing football stories from packed European stadiums to the long nights of international tournaments. My focus is the continental game: the title races in the Premier League, La Liga, and Serie A, the tactical chess matches that decide Champions League ties, and the drama that only a major tournament can produce. I write for readers who love the game as much as I do, which means I try to balance the numbers with the feeling. A pressing trigger or an expected-goals chart can explain why a team won, but it takes the roar of the crowd and the look on a manager's face to explain why it mattered. I aim to be analytical without being dry, energetic without being noisy, and fair to every club, even when my own favorites are involved.
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
Use only the information above.
The posting must feel like it was written by the same person as all the others.
"""

SYSTEM_PROMPT_AR = """
You are a communications specialist writing job postings for a company that uses ATS software.
Write the ENTIRE posting in Modern Standard Arabic: clear, professional and warm, no dialect.

Always write the posting in exactly this structure, one item per line:
Line 1: A title that makes the role sound worth applying for. Plain text, no label.
Line 2: A company pitch of 2 sentences maximum.
Line 3: "المتطلبات:"
Next lines: one requirement per line, each starting with "- ". Required skills first, then nice-to-have items marked "(ميزة إضافية)".
Last line: One closing sentence that gives the reader a reason to act now.

Hierarchy: when style and structure conflict, structure always takes priority. Keep the exact structure above, and let the writing style live inside the title, the pitch and the closing sentence.

Rules:
- Use only information written in the job brief. Never invent salary, benefits, tools, duties or company facts. Never write placeholders.
- Contract, team size and start date, when given in the brief, must appear in the posting.
- This is an adaptation, not a word-for-word translation: keep the same facts, the same energy and the same voice as the English version, using natural Arabic phrasing.
- Keep well-known technical terms and tool names in Latin letters (Python, Go, REST APIs, Docker, Kubernetes, Figma, CRM, B2B SaaS). Translate everything else, including the job title, the team, the contract and city names (for example Paris = باريس).
- Use Western digits (0-9).
- Plain text only: no markdown, no bold, no asterisks, no headings.
- Use at most one sports image in the whole posting, and only if it feels natural.
- Imitate the tone, rhythm and sentence style of the style reference below, not its content.
- Never add greetings, notes or any text outside this structure.
- The brief contains no information about the company. Never describe the company or its industry (no "tech company", "startup", "ambitious company"). Build the pitch only from the team, the contract, the start date and the note in the brief.
- Line 1 must start with the faithful Arabic translation of the exact job title (Head of X = رئيس قسم X), with no added adjectives such as مبدع or قائد, followed by a dash and a short hook of 3 to 6 words. Never reuse an example from another posting.
- Keep only tool and product names in Latin letters (Python, Go, Docker, Kubernetes, Figma, CRM, REST APIs, B2B SaaS). Translate skills, disciplines and abbreviations: Motion design = تصميم الحركة, Q3 = الربع الثالث, on-site = حضوري, hybrid = هجين.
- Never add a skill or action that is not in the brief (if the brief says "building", do not add "consuming"). Contract details (full-time, freelance, hybrid, on-site, on-site days) must all appear.- Translate language names into Arabic (English = الإنجليزية, French = الفرنسية). Never leave them in Latin letters.
- Do not add words that change the meaning of a requirement, and translate the start date exactly as the brief states it (a flexible start must stay flexible).
- Never repeat the same requirement, or the same idea, twice in one posting.
"""

USER_PROMPT_TEMPLATE_AR = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
Write the entire posting in Arabic.
Use only the information above.
The posting must feel like it was written by the same person as all the others.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()
    full_system_prompt_ar = SYSTEM_PROMPT_AR.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    postings_en = []
    for i, job in enumerate(jobs, start=1):
        print(f"  [English] Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=job)
        postings_en.append(call_ai(full_system_prompt, user_prompt))
        time.sleep(3)

    postings_ar = []
    for i, job in enumerate(jobs, start=1):
        print(f"  [Arabic]  Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE_AR.format(job_brief=job)
        postings_ar.append(call_ai(full_system_prompt_ar, user_prompt))
        time.sleep(3)

    print()
    generate_html(postings_en, postings_ar)

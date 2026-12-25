"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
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
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 3500  # Emails must be short: 5 to 8 lines

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- CLIENT_EMAILS -->"
HTML_EMAILS_PLACEHOLDER_UPDATED = "<!-- CLIENT_EMAILS_UNCERTAIN -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">Original emails</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS -->
        </div>

        <h2 class="section-title">Updated emails: data may be outdated</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS_UNCERTAIN -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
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
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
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
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def format_emails(emails: list) -> str:
    """Format a list of emails into HTML blocks."""
    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">Client {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_emails)


def generate_html(emails_original: list, emails_updated: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """Generate index.html with the original and the updated emails."""
    html = HTML_TEMPLATE
    html = html.replace(HTML_EMAILS_PLACEHOLDER, format_emails(emails_original))
    html = html.replace(HTML_EMAILS_PLACEHOLDER_UPDATED, format_emails(emails_updated))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(emails_original)} original + {len(emails_updated)} updated email(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================

SYSTEM_PROMPT = """
You are a sales representative at a software company.
You write short, personalized outreach emails to prospects who have already shown interest.
Tone: professional, warm and concrete. No hype, no flattery, no buzzwords.

Always write the email in exactly this format, one item per line, with no blank lines:
Subject: [a short subject line that mentions a real detail from the profile]
[Greeting with the contact's first name],
[2 to 3 lines of body text]
[One line with a clear call to action]
Best regards,
Sales Representative

Rules:
- Maximum 8 lines in total, counting the subject, the greeting and the sign-off.
- Address the email to the contact by first name. If the profile gives no contact name, greet with "Hello," and never invent a name.
- Use only information explicitly written in the profile. Never invent facts, numbers, results, customers, product features or deadlines.
- Reference at least 2 specific details from the profile (company name, size, current tools, pain point, note), woven naturally into the sentences. Do not copy the profile line by line.
- If a field is missing or unknown, simply do not mention it. Never say that information is missing, unknown or "on file", and never mention a CRM or a database.
- Never guess the reasons behind something the profile leaves unexplained.
- Never describe what our product or platform does or can do. No claims about features, speed, security, risk reduction or results (for example "our platform can...", "instant", "secure", "real-time"). Talk about the prospect's situation, and you may say you would like to discuss how you could help, nothing more specific.
- If almost every field is unknown, write a short honest introduction: subject "Quick question", greeting "Hello,", one line saying you would like to learn how their team currently organizes its work, one line proposing a short call this week, then the sign-off. Do not mention any industry, tool, software, project, problem or gap. Do not state or imply anything about earlier conversations. Ask at most one question.- The call to action must be concrete: propose a short call this week and ask the contact to reply.
- Plain text only: no markdown, no bold, no asterisks, no placeholders in square brackets.
- Never add notes or any text outside the email.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Address it to the contact by name if the profile gives one.
Reference at least 2 specific details from the profile when they are available.
Use only the information above.
"""

UNCERTAINTY_RULE = """
Data freshness: the profile comes from a CRM export and may be out of date (the contact may have changed role, and the pain point may have changed or been solved). Handle this naturally, without apologizing and without any disclaimer:
- Present what you know as your understanding, with phrasing such as "From what I understand", "My understanding is" or "As far as I can see", instead of stating it as an absolute fact.
- Include one short, natural question inside one of the body lines that invites the contact to confirm or correct the situation (for example whether this is still a priority for their team). Do not add an extra line for it: the 8-line maximum still applies, and the call to action stays.
- Never use the words "outdated", "old", "CRM", "database", "sorry" or "apologize", and never state that the information might be wrong.
- If the profile has almost no information, this rule does not apply at all: do not use "From what I understand" or any similar phrase, and follow only the short introduction rule."""

# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    system_prompt_updated = SYSTEM_PROMPT.strip() + "\n\n" + UNCERTAINTY_RULE.strip()

    emails_original = []
    for i, client in enumerate(clients, start=1):
        print(f"  [Original] Processing client {i}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)
        emails_original.append(call_ai(SYSTEM_PROMPT, user_prompt))
        time.sleep(3)

    emails_updated = []
    for i, client in enumerate(clients, start=1):
        print(f"  [Updated]  Processing client {i}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)
        emails_updated.append(call_ai(system_prompt_updated, user_prompt))
        time.sleep(3)

    print()
    generate_html(emails_original, emails_updated)

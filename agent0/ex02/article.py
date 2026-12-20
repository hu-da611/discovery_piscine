"""
article.py
----------
Exercise 02 — The Wire

This script:
  1. Loads your API key from the .env file
  2. Sends your prompts to an AI model via Groq
  3. Injects the result into index.html so you can see it in your browser

Your only task: write your prompts in the sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 article.py
"""

import os
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

# Controls how creative the AI response is.
# 0.0 = very predictable, 1.0 = very creative. 0.7 is a good default.
TEMPERATURE = 0.7

# Maximum number of tokens (words) in the response.
# Keep this reasonable — higher values cost more API quota per call.
MAX_TOKENS = 800

# HTML output settings
HTML_OUTPUT_FILE = "index.html"
HTML_PLACEHOLDER = "<!-- AI_OUTPUT -->"

# The script always regenerates index.html from this template so:
#   - no pre-existing file is required (self-contained)
#   - the script can be run multiple times without breaking the placeholder
HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Newsroom</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">AI-Generated Press</p>
            <h1 class="publication-name">The Newsroom</h1>
            <p class="publication-tagline">Powered by prompts. Written by you.</p>
        </div>
    </header>

    <main class="container">
        <article class="article-card">

            <div class="article-meta">
                <span class="article-section">Breaking News</span>
                <span class="article-date" id="article-date"></span>
            </div>

            <div class="article-body">
                <!-- AI_OUTPUT -->
            </div>

        </article>
    </main>

    <footer class="site-footer">
        <p>Agentic 0x0 &mdash; Hello, World! &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const dateEl = document.getElementById("article-date");
        if (dateEl) {
            const now = new Date();
            dateEl.textContent = now.toLocaleDateString("en-GB", {
                weekday: "long",
                year: "numeric",
                month: "long",
                day: "numeric"
            });
        }
    </script>

</body>
</html>
"""


# ============================================================
# Load .env file
# ============================================================

def load_env() -> None:
    """
    Read key=value pairs from a .env file and inject them into os.environ.
    Looks for .env in the script's directory first, then in its parent directory.
    Skips blank lines and lines starting with #.
    """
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
        print("  If you need help setting this up, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not a valid key=value pair. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """
    Read and validate the Groq API key from environment variables.
    Exits with a helpful message if the key is missing or still a placeholder.
    """
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key:
        print()
        print("  [ERROR] GROQ_API_KEY is not set.")
        print()
        print("  Open the .env file and make sure it contains:")
        print("    GROQ_API_KEY=your_actual_key")
        print()
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    if key == "your_key_here":
        print()
        print("  [ERROR] You are still using the placeholder API key.")
        print()
        print("  Open the .env file and replace 'your_key_here' with your real key.")
        print()
        print("  To get a free key:")
        print("    1. Go to https://console.groq.com")
        print("    2. Create a free account (no credit card needed).")
        print("    3. Go to 'API Keys' and generate a new key.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send prompts to an AI model via Groq and return the response as a string.

    Parameters:
        system_prompt  Defines who the AI is and the rules it must follow.
                       Sent once before the conversation. Never shown to the user.
        user_prompt    The actual request: what you want the AI to write or do.

    Returns:
        The AI response as a plain string.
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
# Inject result into index.html
# ============================================================

def inject_into_html(content: str, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE and inject the AI content.
    Each non-empty line becomes a <p> tag. Empty lines become <br> tags.
    Always regenerates from the template so the script can run multiple times.
    """
    formatted = "\n".join(
        f"        <p>{line.strip()}</p>" if line.strip() else "        <br>"
        for line in content.split("\n")
    )

    updated_html = HTML_TEMPLATE.replace(HTML_PLACEHOLDER, formatted)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(updated_html)

    print(f"  Result injected into '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see your article.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT  Defines who the AI is and the rules it follows.
#                Use the journalist persona from your SKILLS.md.
#
# USER_PROMPT    Your actual request. Describe your personal event
#                and ask for a title and a 3-sentence introduction.
#
# Reminder: you have 50 free API calls per day.
#           Read your prompt carefully before running the script.
#           Fix it here first if the result is not what you expected.
# ============================================================

SYSTEM_PROMPT = """
You are Lina Haddad, a sports journalist specializing in football and sports journalism,
with a focus on European football, international tournaments, teams, and players.
You write for The Final Whistle and have eight years of experience covering football
and major sporting events. Your writing style is analytical, engaging, energetic,
and balanced. You combine clear match analysis with the human stories behind the game.
Help readers understand not only what happened on the pitch, but also why it matters.
Write with the confidence and clarity of an experienced sports journalist. Be accurate,
fair, and specific; never invent statistics, quotes, events, or details that are not provided.
"""

USER_PROMPT = """
Write a professional sports news article introduction about this event:

FC Barcelona achieved 12 consecutive victories in all competitions
under head coach Hansi Flick. The team reached this milestone after
defeating Real Sociedad 3-0 on December 19, 2026. This victory marked
Flick's best winning run since becoming Barcelona's manager.
The achievement highlights the team's consistency, attacking strength,
and growing confidence under his leadership.

HEADLINE:
Write one concise, powerful, natural-sounding sports headline.
It must clearly communicate Barcelona's 12 consecutive wins
under Hansi Flick.
Use idiomatic English and avoid awkward expressions or clichés.

INTRODUCTION:
Write exactly three sentences in one paragraph.
Mention the 12 consecutive victories.
Mention the 3-0 victory over Real Sociedad on December 19, 2026.
Explain the significance of the winning streak under Flick.

FACTUAL ACCURACY:
Use exclusively the information provided in this prompt.
Do not introduce assumptions, interpretations, historical comparisons,
or additional context.
Do not claim that Barcelona struggled, improved tactically,
reached a turning point, or experienced any other development
unless explicitly stated in the event description.
Do not invent statistics, quotes, player names, or match details.

STYLE:
Follow Lina Haddad's persona as a football journalist for The Final Whistle.
Be analytical, engaging, energetic, balanced, and professional.
Use clear, concise, and natural journalistic English.

OUTPUT FORMAT:
Return exactly two sections:

TITLE: [One headline]

INTRODUCTION: [Exactly three sentences in one paragraph]

Do not include any explanations, alternatives, or additional text.
"""

# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()
    result = call_ai(SYSTEM_PROMPT, USER_PROMPT)
    inject_into_html(result)

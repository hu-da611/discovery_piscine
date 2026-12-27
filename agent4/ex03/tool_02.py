"""
tool_02.py
----------
Professional Communication Assistant

Reads message.txt from the script's folder, asks for the message type
(Email, WhatsApp, or LinkedIn), purpose, and optional recipient name,
calls the Groq API to rewrite it in professional English, checks the
output format, prints it, and injects it into dashboard/index.html.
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

MESSAGE_FILE     = os.path.join(SCRIPT_DIR, "message.txt")
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")

TOOL_SECTION = "TOOL_02_OUTPUT"

SECTION_LABELS = (
    "SUBJECT",
    "MESSAGE",
    "SHORT VERSION",
)

VALID_TYPES = {
    "email":    "Email",
    "whatsapp": "WhatsApp",
    "linkedin": "LinkedIn",
}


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

    # Format each non-empty line, highlighting the block headers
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
        print("  Make sure the file is in the same folder as tool_02.py.")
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
# Helper: Check output format
# ============================================================

def has_valid_format(content: str, message_type: str) -> bool:
    found_labels = set()
    for raw_line in content.split("\n"):
        stripped = raw_line.strip()
        if not stripped:
            continue
        normalized = stripped.rstrip(":").strip().upper()
        if normalized in SECTION_LABELS:
            found_labels.add(normalized)

    if message_type == "Email":
        return {"SUBJECT", "MESSAGE", "SHORT VERSION"}.issubset(found_labels)

    return (
        "MESSAGE" in found_labels
        and "SUBJECT" not in found_labels
        and "SHORT VERSION" not in found_labels
    )


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
You are a precise Professional Communication Assistant.

Produce plain text in English. Each block must start with its label alone on its own line, and the content follows on the next lines:

If Type is Email, output these three blocks in this exact order:
1. SUBJECT
- Maximum 10 words.
2. MESSAGE
- A greeting, 2 to 4 short paragraphs, and "Best regards," as the sign-off, without a name.
3. SHORT VERSION
- A version of 2 to 3 lines, maximum 40 words.

If Type is WhatsApp, output only this block:
1. MESSAGE
- One short, friendly and professional message, maximum 60 words, no subject, and no SHORT VERSION.

If Type is LinkedIn, output only this block:
1. MESSAGE
- One direct and polite message, maximum 70 words, no subject, and no SHORT VERSION.

Constraints:
- Keep the original meaning and intention exactly. Never add information that is not in the original message or in the purpose (no names, dates, numbers, reasons, promises or requests).
- Match the tone to the purpose (an apology stays an apology, a follow-up stays polite and direct), without exaggerated flattery.
- If a recipient name is given, greet with it. If not, greet with "Hello," and never invent a name.
- Write names of people and companies in standard English letters; keep a name exactly as written if it is already in English.
- Do not translate or quote the original message, and do not explain what you changed.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes or any text outside the blocks above.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    # Load and validate message.txt before asking or calling the AI
    original_message = read_required_file(MESSAGE_FILE, "original message")

    raw_type = input("  Message type (Email, WhatsApp, or LinkedIn): ").strip()
    message_type = VALID_TYPES.get(raw_type.lower())
    if not message_type:
        print()
        print("  [ERROR] Message type must be Email, WhatsApp, or LinkedIn.")
        print()
        sys.exit(1)

    purpose = input("  Purpose: ").strip()
    if not purpose:
        print()
        print("  [ERROR] Purpose cannot be empty.")
        print()
        sys.exit(1)

    recipient_input = input("  Recipient name (optional, press Enter to skip): ").strip()
    recipient_name = recipient_input if recipient_input else "not given"

    user_prompt = f"""Use only what is in the Type, Purpose, Recipient Name, and Original Message sections below. Do not invent or add any facts, names, dates, numbers, reasons, promises, or requests outside them.

=== TYPE ===
{message_type}

=== PURPOSE ===
{purpose}

=== RECIPIENT NAME ===
{recipient_name}

=== ORIGINAL MESSAGE ===
{original_message}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)

    if not result:
        print()
        print("  [ERROR] The AI returned an empty response.")
        print(f"  Try increasing MAX_TOKENS (currently {MAX_TOKENS}) and run again.")
        print()
        sys.exit(1)

    if not has_valid_format(result, message_type):
        print("[WARNING] The output does not follow the expected format.")
        print()

    print(result)
    print()
    inject_into_dashboard(result)
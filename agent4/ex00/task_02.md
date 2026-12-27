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
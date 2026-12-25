# SKILLS.md — Sales
<!--
    This is your Sales SKILLS.md.
    Do not overwrite your files from the previous projects.
    You now have 4 SKILLS.md files total.

    Fill in each section as you complete the exercises.
    Raw data (test results, prompts pasted) goes in README.md.
    This file is for your insights, decisions, and reflections only.
-->

## Data vs Invention
<!--
    Fill this in after Exercise 00.
    The Test A and Test B results go in README.md — not here.
-->

**Which specific details appeared in Test B, and why it is more effective (3 sentences):**
Test B used Sophie's name and role, the company name, the 120 employees, the Excel and paper-based records, the missing centralized patient data system, and the Q3 audit. These details show the recipient that the email was written for her situation, and the Q3 audit gives a concrete reason to reply now. Test A, in contrast, was a generic template full of placeholders that could be sent to any hospital and would be ignored.

**What would happen without "Do not invent" (1 sentence):**
Without that instruction the AI would fill any gap in the profile with plausible but false claims, like the "100% HIPAA-compliant" and "[X] hours saved" it invented in Test A, which could damage trust with the prospect.

---

## Reading the Room
<!--
    Fill this in after Exercise 01.
    The two Step 2 results go in README.md — not here.
-->

**What changed, and why "do not invent" matters in sales (2 sentences):**
The two emails were very close because the Step 2 prompt already said "Do not invent anything", but the version with the system prompt was a little more natural and added a neutral sign-off instead of an invented name. In sales the constraint matters because a single false claim about a prospect (a wrong tool, a wrong pain point, a made-up result) destroys trust immediately, and the system prompt applies that rule to every email without relying on the user to repeat it.

---

## First Email
<!--
    Fill this in after Exercise 02.
    The system prompt and user prompt template go in README.md — not here.
-->

**What the email would look like without the client data (2 sentences):**
Without the client data the AI would only know that we are a software company, so it would write a generic template full of placeholders like [Prospect's Organization] and [X] hours saved, exactly like Test A in Exercise 00. Such an email would invent benefits and claims, could be sent to any company, and would most likely be ignored.

---

## Three Clients No Excuses
<!--
    Fill this in after Exercise 03.
    Which client was hardest and what you added to the system prompt go in README.md.
-->

**How the AI handled the uncertainty, and whether the email still felt natural (2 sentences):**
With the extra rule, the AI presented the data as its understanding ("From what I understand...") and added one short confirmation question ("is that still a priority for your team?") without apologizing or mentioning that the data might be old, so the emails still sounded natural. For the empty profile the rule correctly did not apply, and the email stayed a short honest introduction.

**3 tips for personalized content from data:**
1. Say what the AI must not claim, not only what it must use: forbidding invented facts was not enough until I also forbade describing what the product does, because the AI filled that gap with product features.
2. Decide the exact behavior for missing data in the prompt (a fixed greeting, a fixed short introduction), and test the prompt on the emptiest profile first, because that is where the AI starts to invent a company, a tool or a past conversation.
3. Treat uncertainty as phrasing, not as a disclaimer: ask the AI to present data as its understanding and to add one natural confirmation question, and check your own banned words against the real data, since I banned a word that appears in the profile itself.
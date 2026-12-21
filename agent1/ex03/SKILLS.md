# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

## System Prompt Observations
<!--
    Fill this in after Exercise 00.
    Paste the results of Test A and Test B, then explain the difference.
-->

**Test A result (everything in one message):**
Candidate Summary: Alice Martin

Alice Martin is a mid-level marketing professional with 5 years of industry experience. She combines strong content and organic growth capabilities (SEO and copywriting) with project management skills, making her well-suited for roles that require both hands-on campaign execution and cross-functional coordination.

**Test B result (with system prompt):**
Candidate Alice Martin has 5 years of professional experience in marketing. Her listed skills include SEO, copywriting, and project management. Additional details such as job titles, industry sector, education, and measurable outcomes are not specified in the provided record.

**Why the system prompt approach is more reliable:**
The system prompt fixes the role, the length limit and the rules once, before any candidate is processed, so the AI cannot decide on its own what to add. In Test A it invented a seniority level and gave an opinion; in Test B it stuck to the facts and flagged what was missing. That predictability is what makes the output usable across many profiles.

 
## Chosen Approach
I will always put the role, the output format and the rules in the system prompt, and send only the candidate data as the user prompt. This stops the AI from inventing details or adding opinions, and it keeps the structure identical across all 47 profiles, which is what a hiring committee and an ATS need.

---

## Format Tests
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Sophie Bernard is a customer support manager with three years of experience and a Bachelor's degree in Business Administration.
STRENGTHS: She brings practical strengths in conflict resolution, CRM tool usage, and fluent English communication suited for managing client-facing support operations.
WATCH OUT: No specific CRM platforms, team sizes managed, measurable support metrics, or target role requirements are provided.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result: 
Sophie Bernard brings three years of management experience in customer support, making her a strong candidate for mid-level support or customer success leadership roles.
Her skills in conflict resolution and CRM tools directly match the core operational and interpersonal needs of a customer-facing management position.
Fluency in English and a Bachelor in Business Administration provide a solid foundation for clear communication and structured business execution.
The profile is missing key details such as team size managed, specific CRM platforms used, measurable performance outcomes, and other spoken languages.
Recommend advancing her to a screening call to clarify her leadership scope, target KPIs, and hands-on technical proficiency.
During the interview, ask her to walk through a difficult customer escalation she resolved and explain how she trains and retains support staff.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie Bernard brings three years of customer support management experience, a relevant business administration degree, fluent English, and essential skills in conflict resolution and CRM tools.

**My recommendation to the hiring committee:**
I recommend Format A (labeled fields): the field names are fixed, so an ATS can reliably extract each value, and the three fields force the AI to cover the profile, the strengths and the gaps every time. Format B drifted into recommendations and interview advice with a variable number of bullets, and Format C is too short to compare candidates.

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose it because fixed field names make the output machine-parseable for an ATS while still covering the profile, the strengths and the gaps.

---

## First Card Prompts
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
SYSTEM_PROMPT = """
You are an HR recruiter at a tech company that uses ATS software.
You write standardized candidate cards from raw profiles.

Always respond in exactly this format, one item per line:

NAME: [candidate full name]
ROLE: [current or last role]
SKILLS:
- [skill 1]
- [skill 2]
- [skill 3]
VERDICT: [one sentence recruiter verdict]

Rules:
- Use only information written in the profile. Never invent or assume anything.
- Maximum 3 skills, one per line, each starting with "- ".
- If a piece of information is missing or unknown, write "Not provided" in its place.
- The verdict is exactly one sentence, based only on the facts in the profile.
- Plain text only: no markdown, no bold, no asterisks, no headings.
- Never add greetings, introductions, notes or any text outside this format.
"""

**User prompt template used in profile.py:**
USER_PROMPT_TEMPLATE = """
Here is the candidate profile to summarize:

{candidate_profile}

Write a candidate card following the format defined in your instructions.
Use only the information above
"""

**What would happen without the system prompt:**
Without the system prompt, the AI would choose its own structure, tone and length, so the card could contain headings, an invented seniority level or a personal opinion. The page would then display unpredictable text instead of a fixed NAME / ROLE / SKILLS / VERDICT card.

---

## Robustness Rules
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
Candidate 3 (the incomplete profile, with every field set to "unknown") is the one that would break a format designed only for complete profiles. A prompt that only defines NAME / ROLE / SKILLS / VERDICT does not say what to write when there is nothing to summarize, so the AI is free to invent a name and skills, to refuse in free text, or to drop fields.

**How I handled the incomplete profile:**
I added explicit rules to the labeled system prompt: write "Not provided" for any missing field, and when the profile has no usable information at all, keep the same four fields, write "Not provided" for NAME and ROLE, a single "- Not provided" under SKILLS, and use a fixed verdict ("Profile incomplete, no assessment possible."). The result is a card that has the same structure as the others and contains no invented data.

**How I adapted for the prose version (plot twist):**
I kept the same information (name and role, up to three skills, a verdict) but replaced the fields with three fixed sentences in a single paragraph, and explicitly forbade labels, field names, colons used as labels, bullets and markdown. I also forced a single line without line breaks, because the script wraps every line in its own paragraph, and I gave the empty profile one fixed sentence ("No candidate information was provided, so this profile cannot be assessed.").

**3 rules for writing a robust system prompt:**
1. Always say what to do when data is missing. If the prompt does not cover an empty or incomplete input, the AI will fill the gap by inventing something. Give an exact fallback value (for example "Not provided") and, for an empty input, an exact fixed output.
2. Use only the facts in the input, and say so explicitly. Without "never invent or assume anything", the AI adds seniority levels and opinions that nobody wrote. Also forbid the specific things you saw it add.
3. Write the output format down precisely and test it on the worst input, not the best one. Give exact field names, counts and line structure, say what is forbidden (markdown, extra text), and always run the prompt on the incomplete or strange profile before trusting it on the good ones.
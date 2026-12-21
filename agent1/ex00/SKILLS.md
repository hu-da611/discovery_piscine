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
(paste here)

Result:
(paste here)

**Format B — Bullet list:**
System prompt used:
(paste here)

Result:
(paste here)

**Format C — One-line verdict:**
System prompt used:
(paste here)

Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)

# Agentic 1x0 — Follow the Rules

## System Prompt Observations

**Candidate profile used for both tests:**
Name: Alice Martin
Experience: 5 years in marketing
Skills: SEO, copywriting, project management

### Test A — everything in one message

Prompt:
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.

Result:
Candidate Summary: Alice Martin

Alice Martin is a mid-level marketing professional with 5 years of industry experience. She combines strong content and organic growth capabilities (SEO and copywriting) with project management skills, making her well-suited for roles that require both hands-on campaign execution and cross-functional coordination.

### Test B — system prompt + user message

System prompt:
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

User message:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.

Result:
Candidate Alice Martin has 5 years of professional experience in marketing. Her listed skills include SEO, copywriting, and project management. Additional details such as job titles, industry sector, education, and measurable outcomes are not specified in the provided record.

### Comparison

Test A added a title, invented a seniority level ("mid-level") that was never given, and ended with an opinion about the candidate. Test B stayed within 3 sentences, added no opinion, and flagged the missing information instead of guessing. Sending the same message twice in each conversation gave the same output, but only the system prompt guarantees that the rules stay the same across different candidates.
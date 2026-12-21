# Agentic 1x0 — Follow the Rules

## Format Robustness

**Which candidate broke my format:**
Candidate 3 (the incomplete profile, with every field set to "unknown") is the one that would break a format designed only for complete profiles. A prompt that only defines NAME / ROLE / SKILLS / VERDICT does not say what to write when there is nothing to summarize, so the AI is free to invent a name and skills, to refuse in free text, or to drop fields.

**How I handled the incomplete profile:**
I added explicit rules to the labeled system prompt: write "Not provided" for any missing field, and when the profile has no usable information at all, keep the same four fields, write "Not provided" for NAME and ROLE, a single "- Not provided" under SKILLS, and use a fixed verdict ("Profile incomplete, no assessment possible."). The result is a card that has the same structure as the others and contains no invented data.

**How I adapted my system prompt for the prose version:**
I kept the same information (name and role, up to three skills, a verdict) but replaced the fields with three fixed sentences in a single paragraph, and explicitly forbade labels, field names, colons used as labels, bullets and markdown. I also forced a single line without line breaks, because the script wraps every line in its own paragraph, and I gave the empty profile one fixed sentence ("No candidate information was provided, so this profile cannot be assessed.").
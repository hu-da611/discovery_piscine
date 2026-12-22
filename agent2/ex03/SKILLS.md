# SKILLS.md — Communications
<!--
    This is your Communications SKILLS.md.
    Do not overwrite your journalist or HR files.
    You now have 3 SKILLS.md files and will need all of them.

    Fill in each section as you complete the exercises.
    Raw data (test results, prompts pasted) goes in README.md.
    This file is for your insights, decisions, and reflections only.
-->

## Persona Combination
<!--
    Fill this in after Exercise 00.
    The 3 test results go in README.md — not here.
-->

**What worked, what conflicted, how Test C compares (3 sentences):**
The HR prompt gave a fixed, parseable structure but read like a legal notice, while the journalist prompt had more voice but produced a long, unstructured text with invented details such as mentorship and markdown headings. When both were combined in Test C, the structure from the HR prompt was respected but the journalist style shrank to a few football words like "digital pitch" and "tactical advantages". Test C is therefore more consistent than B and more engaging than A, but it still does not read like a real job posting.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the HR structure (the three fixed fields) over the journalist style, which only survived as vocabulary.

---

## Instruction Hierarchy
<!--
    Fill this in after Exercise 01.
    The prompts and results go in README.md — not here.
-->

**What changed and why hierarchy matters (2 sentences):**
With an explicit priority rule, the posting became more scannable: the contract and requirements moved onto their own lines and the opening sentence became shorter, while the journalist voice stayed in the opening and closing. Without the rule the AI had to guess which constraint mattered more, and it spent the cost on structure and accuracy instead.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure should take priority over style, because a posting that an ATS cannot parse or a candidate cannot scan quickly is never read, whereas style can still live inside the structure.

---

## First Posting
<!--
    Fill this in after Exercise 02.
    The system prompt and style reference go in README.md — not here.
-->

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose Lina's own first-person introduction because it is a real sample of her voice, balancing analysis with feeling in short, energetic sentences, rather than a description written about her.

**How the style reference changed the output (2 sentences):**
In Exercise 00 and 01, describing the style with adjectives produced scattered football words ("digital pitch", "starting lineup") on top of the structure, whereas with the reference the voice appears in the rhythm and the strong verbs of the title and the closing ("Own the Core", "shape the future"). The effect is subtler, but it stays inside the fixed structure instead of competing with it.

---

## Publish It
<!--
    Fill this in after Exercise 03.
    Which job was hardest and what changed for the language version go in README.md.
-->

**What surprised me about how the AI handled the language change (2 sentences):**
The structure and the voice held well in Arabic: the AI adapted the postings with natural phrasing (for example "رئيس قسم نجاح العملاء" and "أن يقود العمل وليس فقط ينفذه") instead of translating word for word. What surprised me is that without explicit rules it left terms like "Motion design", "Q3" and even "English و French" in Latin letters, and it added small details that were not in the brief, so a language change needs its own rules and not just the sentence "write in Arabic".

**3 tips for consistent content across different inputs:**
1. Write the structure line by line (what goes on line 1, line 2, the last line) with fixed labels, and test your prompt first on the brief that has the least information, because that is where the AI starts to fill the gaps by itself.
2. When the AI makes a mistake, name that exact mistake in the prompt ("never describe the company, the brief has no company facts") instead of adding a general instruction, and then run again: fix the prompt, never the output. Be careful not to over-correct: my first title rule removed all the hooks from the titles.
3. Show the voice with a real sample text and state the hierarchy (structure first, style lives inside the title, the pitch and the closing sentence); for another language, also say what must stay in the original language (tool names) and what must be translated (everything else), and ask for an adaptation, not a literal translation.

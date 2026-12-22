## Publish It

**Which job was hardest to adapt to your combined style, and why:**
The Brand Designer brief was the hardest. It is the most creative role and the brief gives almost no concrete facts about the company, so in my first run the AI filled the gap with invented company descriptions ("a forward-thinking tech company", "tight-knit Marketing team"), changed the title to "Lead Brand Designer", and repeated "brand identity systems" twice in the requirements. The Backend Developer and Head of Customer Success briefs are full of concrete details (team size, tools, years of experience), so the same prompt held much better on them.

**What I changed in my system prompt to add the language version:**
I kept the English SYSTEM_PROMPT unchanged as a base and created a second prompt, SYSTEM_PROMPT_AR, with the same structure, the same hierarchy rule (structure first, style inside the title, the pitch and the closing sentence) and the same "use only the brief" rules, plus Arabic-specific rules: write in Modern Standard Arabic as an adaptation and not a word-for-word translation, use fixed Arabic labels ("المتطلبات:" and "(ميزة إضافية)"), keep only tool names in Latin letters, and translate everything else, including the job title, language names, "Motion design" and "Q3". The same STYLE_REFERENCE is added to both prompts, so the voice stays the same.

**Changes in posting.py outside the prompts:**
I used my AI in the browser to help me modify the script. The script now loops over the 3 jobs for each language (6 API calls, with a short pause between calls), generates a page with an English section and an Arabic section, and the Arabic section uses dir="rtl". I also added a few lines to style.css for the section titles and the right-to-left card border, and I raised MAX_TOKENS (to the value set in the file) because the model spends part of its budget on reasoning and returned an empty text with the original value.

**What I changed between runs (prompt fixes, not output fixes):**
- Run 1: invented company facts, a changed job title, "English و French" left in Latin letters, "Motion design" and "Q3" untranslated.
- Run 2: company facts and repetitions removed, but titles became too plain ("Backend Developer" only) because my rule was too strict.
- Run 3 (final): the title must start with the exact job title followed by a short hook; contract details must all appear; skills and abbreviations are translated while tool names stay in Latin letters.

**Known remaining flaws in the final run:**
"2 days on-site" is missing in English posting 1, "full-time" is missing in English posting 3, the Arabic posting 1 adds the word "design" to "REST APIs" and repeats "from day one" twice, and Arabic posting 2 ends with "before the end of the year", which suggests a deadline that is not in the brief. I chose to document them instead of running the script again, because each run uses 6 of the 50 daily calls and the output changes every time.
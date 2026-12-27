# Job Application Assistant

## Task Name
Job Application Assistant

## Context
I apply to jobs regularly, and every application needs a cover letter and an email adapted to that specific job. Writing them from scratch each time takes a long time, and I often forget to connect my real skills to what the job actually asks for.

## Input
- Job description: read from the file job_description.txt (I paste the text of the posting there before each run).
- Company name and job title: typed in the terminal.
- My professional information (education, skills, projects, training, languages): read automatically from my_profile.txt.

## Expected Output
Plain text in English (or in the language of the job description), in exactly four blocks, in this order. Each block starts with its label alone on its own line:
1. COVER LETTER: starts with "Dear Hiring Team,", 3 short paragraphs, maximum 250 words, professional and warm tone, ends with "Sincerely," and my name taken from my_profile.txt.
2. APPLICATION EMAIL: one line "Subject: ..." then a body of maximum 120 words that mentions that my CV and cover letter are attached.
3. KEY SKILLS REQUIRED: the 4 to 6 most important skills requested by the job, one per line, each starting with "- ".
4. MATCH: one line "Level: Strong, Medium or Low" with a one-sentence reason, then one line "Matched: ..." and one line "Gaps: ..." listing the skills from the job that are or are not in my profile.

## Constraints
- Use only facts written in my_profile.txt and in the job description. Never invent experience, employers, degrees, years, numbers, projects or tools.
- My profile lists no professional work experience, so never claim years of work experience or employers. Rely on my education, projects, training and certifications.
- Describe my English only with the level written in my profile (B2). Never call it fluent or native.
- If the job asks for something that is not in my profile, do not claim it: list it under Gaps, and in the letter rely on my real, related strengths without lying.
- Mention the company name and the job title, and refer to at least 2 specific requirements of the job. Do not copy sentences from the job description.
- Do not give a percentage for the match.
- Plain text only: no markdown, no bold, no asterisks, no emojis, no placeholders in square brackets.
- Do not add notes, explanations or any text outside the four blocks.
- If the job description or my profile is missing, the tool must print a clear error and must not call the AI.

## Example
**Input:**
Company: Nova Labs. Job title: Junior AI Engineer.
Job description (sample): "We are looking for a junior AI engineer to build and improve machine learning models. Required: Python, PyTorch, SQL, Git, experience deploying models to production. Nice to have: Azure, Streamlit, audio or NLP experience."
My profile: the content of my_profile.txt (Huda Abu Safa, Data Science and AI graduate, PyTorch, Python, SQL, Git, Azure AI Services, Streamlit, Infant Cry Classification project with audio).

**Ideal output (shortened):**
COVER LETTER
Dear Hiring Team,
I am writing to apply for the Junior AI Engineer position at Nova Labs. During my studies in Data Science and Artificial Intelligence at Yarmouk University, I built an Infant Cry Classification System that classifies baby cries from raw audio using PyTorch, Librosa and an M5 CNN, with a Streamlit interface. ...
Sincerely,
Huda Abu Safa
APPLICATION EMAIL
Subject: Application for Junior AI Engineer - Huda Abu Safa
...
KEY SKILLS REQUIRED
- Python
- PyTorch
- SQL
- Git
- Deploying models to production
MATCH
Level: Strong. Most required skills appear in my profile, and the project experience is close to the job.
Matched: Python, PyTorch, SQL, Git, Azure, Streamlit, audio
Gaps: experience deploying models to production
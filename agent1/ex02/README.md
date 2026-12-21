# Agentic 1x0 — Follow the Rules

## First Card

USER_PROMPT_TEMPLATE contains a {candidate_profile} placeholder that the script fills with each candidate's real profile before sending the request, whereas the USER_PROMPT in article.py was one fixed text written for a single article. This matters because one template and one system prompt can now process any number of candidates with the same instructions, which keeps every card in the same format.
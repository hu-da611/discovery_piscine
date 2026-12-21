# Agentic 1x0 — Follow the Rules

## Format Tests

**Profile used for all 3 tests:**
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration

### Format A — Labeled fields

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

### Format B — Bullet list

System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
- Sophie Bernard brings three years of management experience in customer support, making her a strong candidate for mid-level support or customer success leadership roles.
- Her skills in conflict resolution and CRM tools directly match the core operational and interpersonal needs of a customer-facing management position.
- Fluency in English and a Bachelor in Business Administration provide a solid foundation for clear communication and structured business execution.
- The profile is missing key details such as team size managed, specific CRM platforms used, measurable performance outcomes, and other spoken languages.
- Recommend advancing her to a screening call to clarify her leadership scope, target KPIs, and hands-on technical proficiency.
- During the interview, ask her to walk through a difficult customer escalation she resolved and explain how she trains and retains support staff.

### Format C — One-line verdict

System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie Bernard brings three years of customer support management experience, a relevant business administration degree, fluent English, and essential skills in conflict resolution and CRM tools.

### Recommendation

I recommend Format A (labeled fields): the field names are fixed, so an ATS can reliably extract each value, and the three fields force the AI to cover the profile, the strengths and the gaps every time. Format B drifted into recommendations and interview advice with a variable number of bullets, and Format C is too short to compare candidates.
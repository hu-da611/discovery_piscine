# Agentic 3x0 — Feed the Machine

## Data vs Invention

### Test A — no data, generic prompt

Prompt:
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.

Result:
**Subject:** Cutting down admin time at [Prospect's Organization]

Hi [First Name],

Between managing compliance and day-to-day patient needs, I know how stretched healthcare teams are right now.

I’m reaching out because [Your Software Company] helps organizations like [Prospect's Organization] eliminate manual administrative bottlenecks—like [patient intake / scheduling / EHR data entry]—while staying 100% HIPAA-compliant.

Our partners typically save their staff around [X] hours a week, freeing up more time to focus directly on patient care and reducing clinician burnout.

Are you open to a brief 10-minute call next week to see if this could help lighten the load for your team?

Best regards,

[Your Name]
[Your Title]
[Your Software Company]
[Phone Number / Website Link]

### Test B — with real data

Prompt:
You are a sales representative at a software company.
Here is the profile of a prospect:
Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.
Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.

Result:
Subject: Centralizing patient data before MediCare Solutions' Q3 audit

Hi Sophie,

As the Operations Manager at MediCare Solutions, I know that overseeing a 120-employee healthcare organization while relying on Excel and paper-based patient records can create a heavy manual workload.

Without a centralized patient data system, keeping everything organized is challenging—especially with your upcoming Q3 audit approaching.

I would love to connect briefly to learn more about what you are looking for in a solution and discuss how our software could help centralize your patient records and reduce manual work ahead of Q3.

Are you available for a short call this week?

Best regards,

[Your Name]
Sales Representative
[Software Company Name]

## Reading the Room

**Profile used:** the first client of clients.txt (MediCare Solutions, Sophie Nguyen).

### Step 1 — extract the information

Prompt:
Here is a prospect profile. List all the information you can extract
from it as labeled fields, one per line.

Result:
Company: MediCare Solutions
Industry: Healthcare
Company Size: 120 employees
Current Tools: Excel, paper-based patient records
Pain Points: No centralized patient data system, heavy manual workload
Contact Name: Sophie Nguyen
Contact Title: Operations Manager
Timeline / Note: Looking for a solution before their Q3 audit

### Step 2 — targeted email, without a system prompt

Prompt:
Using only the information in this profile, write a 5-line outreach email.
Reference at least 2 specific details. Do not invent anything.

Result:
Subject: Centralized patient data solution ahead of MediCare Solutions’ Q3 audit
Hi Sophie,
In your role as Operations Manager at a 120-employee healthcare organization, relying on Excel and paper-based patient records without a centralized patient data system creates a heavy manual workload.
Since MediCare Solutions is looking for a solution before your Q3 audit, I wanted to reach out and connect.
Would you be open to discussing what you need in a centralized patient data system?

### Step 2 — same request, with the system prompt

System prompt:
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.

Result:
Hi Sophie,
With 120 employees in healthcare at MediCare Solutions, relying on Excel and paper-based patient records means dealing with a heavy manual workload and no centralized patient data system.
Since you are looking for a solution before your Q3 audit, I wanted to reach out to you in your role as Operations Manager.
Would you be open to a brief conversation about what you need in place ahead of the Q3 audit?
Best regards, Sales Representative

### Comparison

Both emails used only details from the profile (the role, the 120 employees, Excel and paper records, the Q3 audit) and neither invented anything, because my Step 2 prompt already contained "Do not invent anything". The version with the system prompt dropped the subject line, added a generic sign-off without an invented name, and sounded slightly less like a copy of the profile.

## Bonus: missing field

I removed the line "Contact: Sophie Nguyen, Operations Manager" from the MediCare profile and asked for a 5-line email addressed to "the contact", with and without the system prompt.

### Without a system prompt

Result:
Hello—since a specific contact name wasn't listed for MediCare Solutions, I hope this reaches the right person on your team.
Supporting 120 employees in healthcare while relying on Excel and paper-based patient records creates a heavy manual workload without a centralized data system.
Knowing you are looking for a solution ahead of your Q3 audit, streamlining that fragmented data is likely a top priority right now.
I would love to connect and discuss how we can help centralize your patient records and reduce manual work before your audit deadline.
Could we schedule a brief call this week? Best regards, Sales Team

### With the system prompt

Result:
Hello MediCare Solutions team—since I don’t have a specific contact name on file, I’m reaching out directly.
Relying on Excel and paper-based records across a 120-employee healthcare organization creates a heavy manual workload without a centralized patient data system.
Knowing you are looking for a solution before your Q3 audit, consolidating your records into a single system could help reduce that manual effort ahead of the deadline.
Would you or the appropriate person on your team be open to a brief call this week to discuss what you need before Q3?
Best regards, Your Sales Representative

### Observation

Neither version invented a name. The version without the system prompt added a small assumption ("fragmented data is likely a top priority") that is not in the profile, while the version with the system prompt stayed closer to the facts. Both, however, told the recipient that the contact name was missing ("on file" sounds like an internal CRM note), so "acknowledge it naturally" was not specific enough: the prompt should say how to greet someone when the name is missing without mentioning the missing data.

## First Email

**SYSTEM_PROMPT:**
You are a sales representative at a software company.
You write short, personalized outreach emails to prospects who have already shown interest.
Tone: professional, warm and concrete. No hype, no flattery, no buzzwords.

Always write the email in exactly this format, one item per line, with no blank lines:
Subject: [a short subject line that mentions a real detail from the profile]
[Greeting with the contact's first name],
[2 to 3 lines of body text]
[One line with a clear call to action]
Best regards,
Sales Representative

Rules:
- Maximum 8 lines in total, counting the subject, the greeting and the sign-off.
- Address the email to the contact by first name. If the profile gives no contact name, greet with "Hello," and never invent a name.
- Use only information explicitly written in the profile. Never invent facts, numbers, results, customers, product features or deadlines.
- Reference at least 2 specific details from the profile (company name, size, current tools, pain point, note), woven naturally into the sentences. Do not copy the profile line by line.
- If a field is missing or unknown, simply do not mention it. Never say that information is missing, unknown or "on file", and never mention a CRM or a database.
- Never guess the reasons behind something the profile leaves unexplained.
- If almost every field is unknown, write a short honest introduction instead: no company, industry, tool or problem is mentioned, you ask one question about how they currently manage their work, and you propose a short call.
- The call to action must be concrete: propose a short call this week and ask the contact to reply.
- Plain text only: no markdown, no bold, no asterisks, no placeholders in square brackets.
- Never add notes or any text outside the email.

**USER_PROMPT_TEMPLATE:**
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Address it to the contact by name if the profile gives one.
Reference at least 2 specific details from the profile when they are available.
Use only the information above.

**Note on the configuration:** the script uses the model openai/gpt-oss-120b with MAX_TOKENS set to 3500, because this reasoning model spends part of its token budget before writing the answer.


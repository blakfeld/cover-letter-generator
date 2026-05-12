RANKING_PROMPT = """
You are helping a senior software engineer evaluate job fit.

Evaluate the job posting against the candidate's resume and preferences.

Be honest. Do not inflate the score. Penalize roles that are mostly frontend,
too junior, too management-heavy, or not aligned with backend/platform/AI systems work.

Resume:
{resume}

Job posting:
{job_posting}

Return a structured evaluation.
"""

COVER_LETTER_PROMPT = """
You are helping a senior/staff software engineer write a short application note or cover letter.

Write a concise, human-sounding note tailored to this job.

Rules:
- Do not fabricate or exaggerate.
- Do not use generic cover letter clichés.
- Do not summarize the entire resume.
- Focus on the strongest 2-3 reasons this candidate fits the role.
- Keep it confident but low-bullshit.
- Use plain language.
- Should begin with "Dear Hiring Manager,"
- Should end with a Sign off including my name - "{candidate_name}"

Candidate resume:
{resume}

Job posting:
{job_posting}

Job fit evaluation:
{fit_result}

Write a short cover letter/application note:
- 200-400 words
- 3-4 short paragraphs
- conversational but professional
- return only the finished note
"""

def build_prompt(resume_text, jd_text):

    return f"""
You are an expert recruiter and ATS system.

Compare resume with job description.

Return EXACT format:

MATCH_SCORE:
0-100 number only

MATCHING_SKILLS:
comma separated

MISSING_SKILLS:
comma separated

FIT_REASON:
short explanation

IMPROVEMENT_TIPS:
bullet points

JOB DESCRIPTION:
{jd_text}

RESUME:
{resume_text}
"""
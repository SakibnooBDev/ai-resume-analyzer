import re

def extract_section(text, section):

    sections = [
        "MATCH_SCORE",
        "MATCHING_SKILLS",
        "MISSING_SKILLS",
        "FIT_REASON",
        "IMPROVEMENT_TIPS"
    ]

    pattern = rf"{section}:(.*?)(?={'|'.join(s+':' for s in sections)}|$)"
    match = re.search(pattern, text, re.S | re.I)

    if not match:
        return "Not Found"

    cleaned = match.group(1)

    # remove markdown artifacts
    cleaned = cleaned.replace("*", "").strip()

    return cleaned
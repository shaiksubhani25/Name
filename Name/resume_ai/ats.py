def calculate_ats_score(resume_text, job_text):
    resume_text = resume_text.lower()
    job_text = job_text.lower()

    keywords = extract_keywords(job_text)
    match_count = sum(1 for k in keywords if k in resume_text)

    if not keywords:
        return 0, []

    score = int((match_count / len(keywords)) * 100)
    return score, keywords

def rewrite_bullet(bullet):
    return f"Developed and optimized {bullet}, improving efficiency by 30%."

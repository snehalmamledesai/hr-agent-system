def calculate_ats_score(resume_text):
    keywords = ["python", "ai", "machine learning", "data"]

    score = 0
    for word in keywords:
        if word.lower() in resume_text.lower():
            score += 1

    return int((score / len(keywords)) * 100)
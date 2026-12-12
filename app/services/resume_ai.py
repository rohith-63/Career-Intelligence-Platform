ACTION_VERBS = ["led", "built", "developed", "designed", "managed", "implemented",
                "achieved", "improved", "launched", "created", "optimized", "automated"]
BUZZWORDS = ["hardworking", "team player", "go-getter", "think outside the box", "detail-oriented"]


def analyze_resume(resume_text, job_description):
    resume_text = resume_text.lower()
    jd_words = {w.strip(".,!?;:") for w in job_description.lower().split()
                if len(w) > 2}

    resume_words = set(resume_text.split())
    matched = jd_words & resume_words
    keyword_score = round(len(matched) / max(len(jd_words), 1) * 100)

    verb_count = sum(1 for v in ACTION_VERBS if v in resume_text)
    buzz_found = [b for b in BUZZWORDS if b in resume_text]

    score = round(keyword_score * 0.7 + min(verb_count, 6) / 6 * 30)
    if buzz_found:
        score = max(score - len(buzz_found) * 3, 0)

    tips = []
    if verb_count < 4:
        tips.append("Start bullet points with strong action verbs (led, built, improved...).")
    if keyword_score < 50:
        tips.append("Add missing keywords from the job description.")
    if buzz_found:
        tips.append(f"Remove generic buzzwords: {', '.join(buzz_found)}.")
    if not tips:
        tips.append("Strong resume! Tailor it per application for best results.")

    return {
        "match_score": score,
        "keyword_score": keyword_score,
        "matched_keywords": sorted(list(matched))[:15],
        "missing_keywords": sorted(list(jd_words - matched))[:15],
        "action_verbs_found": verb_count,
        "tips": tips,
    }

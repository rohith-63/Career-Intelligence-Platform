import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "careers.json")


def load_careers():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def recommend_careers(skills: list, interests: list):
    skills = {s.lower().strip() for s in skills if s.strip()}
    interests = {i.lower().strip() for i in interests if i.strip()}

    results = []
    for career in load_careers():
        req = {s.lower() for s in career["skills"]}
        interest_tags = {i.lower() for i in career["interests"]}

        skill_match = len(skills & req) / max(len(req), 1)
        interest_match = len(interests & interest_tags) / max(len(interest_tags), 1)
        score = round((skill_match * 0.6 + interest_match * 0.4) * 100)

        gaps = list(req - skills)
        results.append({
            "title": career["title"],
            "score": score,
            "matched_skills": sorted(skills & req),
            "skill_gaps": gaps,
        })
    results.sort(key=lambda r: -r["score"])
    return results[:3]

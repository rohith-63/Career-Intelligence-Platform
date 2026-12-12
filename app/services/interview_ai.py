import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "interview_questions.json")

KEYWORD_BANK = {
    "teamwork": ["team", "collaborate", "together", "group"],
    "problem solving": ["problem", "solution", "approach", "analyzed"],
    "leadership": ["led", "initiative", "organized", "responsible"],
    "learning": ["learned", "studied", "course", "improved"],
}


def load_questions():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def get_questions(category=None, limit=5):
    qs = load_questions()
    if category:
        qs = [q for q in qs if q["category"].lower() == category.lower()]
    return qs[:limit]


def evaluate_answer(question, answer):
    answer_lower = answer.lower()
    words = len(answer.split())
    q_key = question.get("category", "").lower()
    expected = KEYWORD_BANK.get(q_key, ["experience", "worked", "project"])
    hits = [k for k in expected if k in answer_lower]

    length_score = min(words / 80 * 100, 100)          # aim for ~80 words
    keyword_score = len(hits) / len(expected) * 100
    score = round(length_score * 0.4 + keyword_score * 0.6)

    feedback = []
    if words < 30:
        feedback.append("Answer too short — expand with a real example (STAR method: Situation, Task, Action, Result).")
    if keyword_score < 60:
        feedback.append(f"Try mentioning: {', '.join(k for k in expected if k not in hits)}.")
    if not feedback:
        feedback.append("Well-structured answer! Practice delivery for fluency.")
    return {"score": score, "feedback": feedback, "keywords_hit": hits}

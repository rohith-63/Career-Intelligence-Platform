SKILL_TREE = {
    "python":        ["variables & data types", "loops & functions", "OOP basics", "file handling", "libraries (requests/flask)"],
    "machine learning": ["linear algebra basics", "statistics", "supervised learning", "model evaluation", "scikit-learn projects"],
    "web development":  ["HTML basics", "CSS & flexbox", "JavaScript fundamentals", "DOM & events", "build a full project"],
    "sql":           ["SELECT queries", "joins", "aggregations", "indexes & optimization", "database design"],
    "data science":  ["pandas", "numpy", "data visualization", "statistics", "capstone analysis project"],
}


def generate_learning_path(goal, hours_per_week):
    goal = goal.lower().strip()
    key = next((k for k in SKILL_TREE if k in goal or goal in k), None)
    if not key:
        return {"goal": goal, "steps": [], "message": "Goal not in library. Try: " + ", ".join(SKILL_TREE.keys())}

    weeks_total = max(len(SKILL_TREE[key]), 4)
    steps = []
    for i, topic in enumerate(SKILL_TREE[key], 1):
        steps.append({
            "week": i,
            "topic": topic,
            "target_hours": round(hours_per_week),
            "milestone": f"Complete a mini-exercise on '{topic}' and write a short summary.",
        })
    return {"goal": goal, "skill": key, "total_weeks": weeks_total, "steps": steps}

COURSE_CUTOFFS = {
    "B.Tech CSE":        {"math": 70, "physics": 65, "chemistry": 50},
    "B.Tech AI/ML":      {"math": 75, "physics": 70, "chemistry": 55},
    "B.Com":             {"math": 55, "accounts": 65, "english": 50},
    "BBA":               {"english": 60, "math": 50, "accounts": 50},
    "B.Sc Biotech":      {"biology": 70, "chemistry": 60, "physics": 50},
}


def evaluate_admission(marks: dict):
    """marks: dict with subject -> score. Returns list of eligible courses with fit score."""
    results = []
    for course, cutoffs in COURSE_CUTOFFS.items():
        total, met = 0, 0
        for subject, cutoff in cutoffs.items():
            score = marks.get(subject, 0)
            total += score
            if score >= cutoff:
                met += 1
        fit = round((total / (len(cutoffs) * 100)) * 100)
        eligible = met == len(cutoffs)
        missing = [s for s, c in cutoffs.items() if marks.get(s, 0) < c]
        results.append({
            "course": course,
            "eligible": eligible,
            "fit_score": fit,
            "missing_subjects": missing,
        })
    results.sort(key=lambda r: (not r["eligible"], -r["fit_score"]))
    return results

def predict_performance(study_hours, attendance, past_score):
    """Weighted scoring model. Returns risk level and predicted score."""
    # Normalize inputs to 0-100 scale
    study_norm = min(study_hours / 5 * 100, 100)   # 5+ hrs/day = 100
    att_norm = attendance                           # already %
    past_norm = past_score

    predicted = round(study_norm * 0.35 + att_norm * 0.30 + past_norm * 0.35)

    if predicted >= 85:
        risk, label = "Low", "Excellent"
    elif predicted >= 70:
        risk, label = "Low", "Good"
    elif predicted >= 50:
        risk, label = "Medium", "Average"
    else:
        risk, label = "High", "At Risk"

    tips = []
    if study_hours < 3:
        tips.append("Increase daily study time to at least 3-4 hours.")
    if attendance < 75:
        tips.append("Attendance below 75% — attend classes regularly.")
    if past_score < 60:
        tips.append("Focus on fundamentals; consider peer tutoring.")
    if not tips:
        tips.append("Great trajectory! Maintain your current routine.")

    return {"predicted_score": predicted, "risk_level": risk, "grade": label, "tips": tips}

import os, sys, tempfile, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.services.admission_ai import evaluate_admission
from app.services.performance_ai import predict_performance
from app.services.career_ai import recommend_careers
from app.services.resume_ai import analyze_resume
from app.services.learning_ai import generate_learning_path
from app.services.interview_ai import evaluate_answer


def make_client(tmp_db):
    app = create_app({"DATABASE_PATH": tmp_db})
    return app.test_client()


def test_index_page():
    with tempfile.NamedTemporaryFile(suffix=".db") as f:
        client = make_client(f.name)
        r = client.get("/")
        assert r.status_code == 200
        assert b"EduCareer AI" in r.data


def test_admission_flow():
    with tempfile.NamedTemporaryFile(suffix=".db") as f:
        client = make_client(f.name)
        r = client.post("/admission/", data={s: 90 for s in
              ["math", "physics", "chemistry", "biology", "english", "accounts"]})
        assert r.status_code == 200 and b"B.Sc. Computer Science" in r.data


def test_performance():
    res = predict_performance(5, 90, 80)
    assert 0 <= res["predicted_score"] <= 100
    assert res["predicted_score"] > 70
    low = predict_performance(1, 40, 30)
    assert low["risk_level"] == "High"


def test_career():
    res = recommend_careers(["python", "machine learning", "sql"], ["data"])
    assert res and res[0]["title"] == "Data Scientist"


def test_resume():
    res = analyze_resume("I led a team and built APIs with python", "python apis docker")
    assert 0 <= res["match_score"] <= 100
    assert "python" in res["matched_keywords"]


def test_learning_path():
    path = generate_learning_path("python", 8)
    assert path["skill"] == "python" and len(path["steps"]) >= 4
    unknown = generate_learning_path("quantum cooking", 5)
    assert unknown["steps"] == []


def test_interview_eval():
    q = {"category": "teamwork", "question": "x"}
    good = evaluate_answer(q, "I collaborated with my team, we worked together and found a solution after analyzing the problem carefully." * 3)
    short = evaluate_answer(q, "yes")
    assert good["score"] > short["score"]


def test_management_crud():
    with tempfile.NamedTemporaryFile(suffix=".db") as f:
        client = make_client(f.name)
        r = client.post("/management/add", data={
            "name": "Test", "email": "t@x.com", "course": "CS",
            "marks": 80, "attendance": 90}, follow_redirects=True)
        assert b"Test" in r.data and b"t@x.com" in r.data
        # duplicate email rejected
        r = client.post("/management/add", data={
            "name": "Dup", "email": "t@x.com", "course": "IT",
            "marks": 70, "attendance": 80}, follow_redirects=True)
        assert b"already exists" in r.data
        client.post("/management/delete/1")
        r = client.get("/management/")
        assert b"No students yet" in r.data


def test_interview_page():
    with tempfile.NamedTemporaryFile(suffix=".db") as f:
        client = make_client(f.name)
        r = client.get("/interview/")
        assert r.status_code == 200

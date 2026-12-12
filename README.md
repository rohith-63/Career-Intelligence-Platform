# EduCareer AI — Education & Career Intelligence Platform

A hackathon build for **Problem Statement 01: AI-Powered Education & Career Intelligence Platform**.

## Features

1. **AI Admission Assistant** — eligibility prediction for courses based on marks/interests
2. **Student Performance Prediction** — predicts pass/fail risk + grade from study hours, attendance, past scores
3. **Career Recommendation Engine** — recommends top 3 career paths with match scores
4. **Smart Student Management** — CRUD dashboard for student records
5. **AI Resume Analyzer** — resume vs job-description match score + improvement tips
6. **Personalized Learning Path Generator** — week-by-week study plan based on skill gaps
7. **AI Interview Preparation Assistant** — question generator + answer evaluation by keyword scoring

## Tech Stack

- Python 3.10+, Flask, SQLite (via standard library `sqlite3`)
- All intelligence is local rule-based/scoring logic — **no external API keys required**

## How to Run

```bash
# 1. Clone / enter the folder
cd career-intelligence-platform

# 2. Create virtual env
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment (optional — copy example)
cp .env.example .env

# 5. Run
python run.py
```

# AI Study Companion and Habit Tracker

A beginner-friendly Flask project that combines study planning, habit tracking, and a small AI/ML recommendation engine.

## What You Will Build

The app lets a student:

- Add study tasks with subject, topic, difficulty, and deadline.
- Track daily habits such as reading, exercise, sleep, and revision.
- See dashboard statistics.
- Get AI/ML-based study recommendations from recent tasks and habit consistency.

## Project Sections

1. **Setup** - install Python, create a virtual environment, and install dependencies.
2. **Database** - use SQLite tables for tasks and habits.
3. **Backend** - create Flask routes for dashboard, tasks, habits, and recommendations.
4. **AI/ML module** - use simple scoring plus TF-IDF similarity to recommend study priorities.
5. **Frontend** - create clean HTML templates and CSS.
6. **Run and test** - start the app locally and try the workflow.

## Setup From Scratch

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Open:

```text
http://127.0.0.1:5000
```

## File Structure

```text
.
├── app.py
├── ml_recommender.py
├── run.py
├── requirements.txt
├── README.md
├── static/
│   └── styles.css
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── habits.html
    ├── recommendations.html
    └── tasks.html
```

## How The AI/ML Part Works

The recommendation module combines:

- **Urgency score** from upcoming deadlines.
- **Difficulty score** from task difficulty.
- **Completion score** so unfinished tasks are prioritized.
- **Habit consistency score** from recent habit completion.
- **TF-IDF similarity** to group related study topics.

This is intentionally lightweight so you can understand it and later replace it with a larger model.

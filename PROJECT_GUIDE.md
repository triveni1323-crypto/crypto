# Complete Project Guide

This guide explains how to build the AI Study Companion and Habit Tracker from scratch.

## 1. Create The Project Folder

Create a folder named:

```text
AI study companion and habit tracker using AIML
```

Inside it, create these folders:

```text
static
templates
instance
```

## 2. Add Dependencies

Use `requirements.txt` for third-party packages:

```text
Flask==3.0.3
scikit-learn==1.5.1
numpy==2.0.1
```

Install them:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 3. Backend Section

The backend lives in `app.py`.

It handles:

- Flask app setup.
- SQLite database connection.
- Table creation.
- Dashboard route.
- Task add and completion routes.
- Habit tracking route.
- AI recommendation route.

Important functions:

- `get_db()` opens the SQLite database.
- `init_db()` creates the `tasks` and `habits` tables.
- `fetch_tasks()` returns study tasks.
- `fetch_habits()` returns habit entries.

## 4. AI/ML Section

The AI/ML logic lives in `ml_recommender.py`.

It uses:

- Deadline urgency.
- Difficulty level.
- Habit consistency.
- TF-IDF text similarity from `scikit-learn`.

The main function is:

```python
build_recommendations(tasks, habits)
```

It returns ranked study suggestions with:

- Priority score.
- Reason.
- Suggested study minutes.

## 5. Frontend Section

The frontend templates live in `templates/`.

Files:

- `base.html` - common sidebar layout.
- `dashboard.html` - summary screen.
- `tasks.html` - task form and task table.
- `habits.html` - habit form and habit table.
- `recommendations.html` - ranked AI study plan.

The CSS lives in:

```text
static/styles.css
```

## 6. Run The Project

Start the app:

```powershell
.\.venv\Scripts\Activate.ps1
python run.py
```

Open:

```text
http://127.0.0.1:5000
```

## 7. Suggested Demo Flow

1. Open the dashboard.
2. Go to **Tasks** and add 3 to 5 study tasks.
3. Go to **Habits** and add recent habit entries.
4. Go to **AI Plan**.
5. Check how the app ranks tasks by urgency, difficulty, related topics, and habit consistency.

## 8. Future Improvements

You can extend this project with:

- Login system.
- Charts for weekly progress.
- Pomodoro timer.
- Export to CSV.
- More advanced ML model trained on student performance data.

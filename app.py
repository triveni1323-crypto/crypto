import os
import sqlite3
from datetime import date
from pathlib import Path

from flask import Flask, g, redirect, render_template, request, url_for

from ml_recommender import build_recommendations


BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "instance" / "study_companion.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key")


def get_db():
    if "db" not in g:
        DATABASE.parent.mkdir(exist_ok=True)
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            topic TEXT NOT NULL,
            notes TEXT,
            difficulty INTEGER NOT NULL,
            deadline TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit_date TEXT NOT NULL,
            name TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            reflection TEXT
        );
        """
    )
    db.commit()


@app.before_request
def ensure_database():
    init_db()


def fetch_tasks():
    return get_db().execute(
        "SELECT * FROM tasks ORDER BY completed ASC, deadline ASC, difficulty DESC"
    ).fetchall()


def fetch_habits(limit=21):
    return get_db().execute(
        "SELECT * FROM habits ORDER BY habit_date DESC, id DESC LIMIT ?",
        (limit,),
    ).fetchall()


@app.route("/")
def dashboard():
    tasks = fetch_tasks()
    habits = fetch_habits()
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    pending_tasks = total_tasks - completed_tasks
    completed_habits = sum(1 for habit in habits if habit["completed"])
    habit_rate = round((completed_habits / len(habits)) * 100) if habits else 0
    recommendations = build_recommendations(tasks, habits)[:3]

    return render_template(
        "dashboard.html",
        tasks=tasks[:5],
        habits=habits[:5],
        recommendations=recommendations,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        habit_rate=habit_rate,
    )


@app.route("/tasks", methods=["GET", "POST"])
def tasks():
    if request.method == "POST":
        get_db().execute(
            """
            INSERT INTO tasks
            (subject, topic, notes, difficulty, deadline, completed, created_at)
            VALUES (?, ?, ?, ?, ?, 0, ?)
            """,
            (
                request.form["subject"].strip(),
                request.form["topic"].strip(),
                request.form.get("notes", "").strip(),
                int(request.form["difficulty"]),
                request.form["deadline"],
                date.today().isoformat(),
            ),
        )
        get_db().commit()
        return redirect(url_for("tasks"))

    return render_template("tasks.html", tasks=fetch_tasks())


@app.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id):
    task = get_db().execute("SELECT completed FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task:
        get_db().execute(
            "UPDATE tasks SET completed = ? WHERE id = ?",
            (0 if task["completed"] else 1, task_id),
        )
        get_db().commit()
    return redirect(url_for("tasks"))


@app.route("/habits", methods=["GET", "POST"])
def habits():
    if request.method == "POST":
        get_db().execute(
            """
            INSERT INTO habits (habit_date, name, completed, reflection)
            VALUES (?, ?, ?, ?)
            """,
            (
                request.form["habit_date"],
                request.form["name"].strip(),
                1 if request.form.get("completed") == "on" else 0,
                request.form.get("reflection", "").strip(),
            ),
        )
        get_db().commit()
        return redirect(url_for("habits"))

    return render_template(
        "habits.html",
        habits=fetch_habits(60),
        today=date.today().isoformat(),
    )


@app.route("/recommendations")
def recommendations():
    return render_template(
        "recommendations.html",
        recommendations=build_recommendations(fetch_tasks(), fetch_habits(30)),
    )


if __name__ == "__main__":
    app.run(debug=True)

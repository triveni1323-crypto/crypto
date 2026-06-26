from datetime import date, datetime

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def _days_until(deadline):
    if not deadline:
        return 30
    deadline_date = datetime.strptime(deadline, "%Y-%m-%d").date()
    return (deadline_date - date.today()).days


def _urgency_score(deadline):
    days_left = _days_until(deadline)
    if days_left < 0:
        return 1.0
    if days_left == 0:
        return 0.95
    return max(0.1, 1 - (days_left / 30))


def _habit_consistency(habits):
    if not habits:
        return 0.5
    completed = sum(1 for habit in habits if habit["completed"])
    return completed / len(habits)


def _similarity_scores(tasks):
    if len(tasks) < 2:
        return [0.0 for _ in tasks]

    documents = [
        f"{task['subject']} {task['topic']} {task['notes'] or ''}".strip()
        for task in tasks
    ]
    matrix = TfidfVectorizer(stop_words="english").fit_transform(documents)
    similarities = cosine_similarity(matrix)
    scores = []

    for index in range(len(tasks)):
        other_scores = np.delete(similarities[index], index)
        scores.append(float(other_scores.max()) if len(other_scores) else 0.0)

    return scores


def build_recommendations(tasks, habits):
    active_tasks = [task for task in tasks if not task["completed"]]
    if not active_tasks:
        return []

    habit_consistency = _habit_consistency(habits)
    similarity_scores = _similarity_scores(active_tasks)
    recommendations = []

    for index, task in enumerate(active_tasks):
        difficulty = int(task["difficulty"]) / 5
        urgency = _urgency_score(task["deadline"])
        related_topic_boost = similarity_scores[index]
        low_habit_penalty = 1 - habit_consistency

        score = (
            urgency * 0.4
            + difficulty * 0.25
            + related_topic_boost * 0.2
            + low_habit_penalty * 0.15
        )

        reason_parts = []
        if urgency > 0.75:
            reason_parts.append("deadline is close")
        if difficulty >= 0.8:
            reason_parts.append("difficulty is high")
        if related_topic_boost > 0.25:
            reason_parts.append("it connects with other topics")
        if habit_consistency < 0.6:
            reason_parts.append("recent habit consistency needs support")

        recommendations.append(
            {
                "task": task,
                "score": round(score * 100, 1),
                "reason": ", ".join(reason_parts) or "balanced priority based on your plan",
                "suggested_minutes": 45 if score > 0.7 else 30 if score > 0.45 else 20,
            }
        )

    return sorted(recommendations, key=lambda item: item["score"], reverse=True)

import os
from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Hardcoded catalog of study tips, subjects, and learning techniques
catalog = [
    {"id": 1, "title": "Active Recall for Biology", "blurb": "Review key concepts without notes to strengthen memory.", "tags": ["biology", "memory", "active recall"], "score": 0},
    {"id": 2, "title": "Spaced Repetition for Math", "blurb": "Revisit formulas at increasing intervals for long-term retention.", "tags": ["math", "spaced repetition", "formulas"], "score": 0},
    {"id": 3, "title": "Pomodoro Technique for Focus", "blurb": "25 min work, 5 min break intervals to maintain concentration.", "tags": ["focus", "time management", "pomodoro"], "score": 0},
    {"id": 4, "title": "Mind Mapping for History", "blurb": "Visualize connections between events and dates.", "tags": ["history", "mind map", "visual"], "score": 0},
    {"id": 5, "title": "Practice Problems for Physics", "blurb": "Solve varied problems to apply concepts.", "tags": ["physics", "practice", "problems"], "score": 0},
    {"id": 6, "title": "Group Study for Chemistry", "blurb": "Discuss mechanisms and quiz each other.", "tags": ["chemistry", "group study", "discussion"], "score": 0},
    {"id": 7, "title": "Teach Back for Computer Science", "blurb": "Explain a topic to someone else to solidify understanding.", "tags": ["computer science", "teach back", "explain"], "score": 0},
    {"id": 8, "title": "Interleaving for Literature", "blurb": "Mix different topics in one study session to improve discrimination.", "tags": ["literature", "interleaving", "mixed"], "score": 0},
    {"id": 9, "title": "Flashcards for Vocabulary", "blurb": "Digital or paper cards with spaced repetition.", "tags": ["vocabulary", "flashcards", "language"], "score": 0},
    {"id": 10, "title": "Summarization for Psychology", "blurb": "Write concise summaries of chapters in your own words.", "tags": ["psychology", "summarization", "writing"], "score": 0}
]

# In-memory feedback storage (simple list of dicts)
feedback_data = []

def recommend(user_tags, top_n=5):
    """Simple keyword overlap scoring."""
    scored = []
    for item in catalog:
        overlap = len(set(user_tags) & set(item["tags"]))
        # Add small random factor to break ties
        score = overlap + random.random() * 0.1
        scored.append((score, item))
    scored.sort(reverse=True, key=lambda x: x[0])
    return [item for _, item in scored[:top_n]]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get selected tags from form
        user_tags = request.form.getlist("tags")
        if not user_tags:
            user_tags = []
        recommendations = recommend(user_tags, top_n=5)
        return render_template("index.html", recommendations=recommendations, selected_tags=user_tags)
    return render_template("index.html", recommendations=None, selected_tags=[])

@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json()
    if data:
        feedback_data.append(data)
        # Simple adjustment: increase score for liked items in future (not persisted across runs)
        if data.get("liked"):
            for item in catalog:
                if item["id"] == data["item_id"]:
                    item["score"] += 0.5
        else:
            for item in catalog:
                if item["id"] == data["item_id"]:
                    item["score"] -= 0.2
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)
# adjust

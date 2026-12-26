import os
import sqlite3
import hashlib
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Store database inside a dedicated 'data' folder for volume mounting
DATA_DIR = "/app/data"
DB_PATH = os.path.join(DATA_DIR, "history.db")

def init_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS matches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name1 TEXT NOT NULL,
                name2 TEXT NOT NULL,
                score INTEGER NOT NULL
            )
        """)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body { font-family: sans-serif; text-align: center; margin-top: 40px; background-color: #ffe6e6; }
        .box { background: white; padding: 30px; border-radius: 10px; display: inline-block; box-shadow: 0 4px 8px rgba(0,0,0,0.1); width: 350px; }
        input { padding: 10px; margin: 5px; border: 1px solid #ccc; border-radius: 5px; width: 80%; }
        button { padding: 10px 20px; background: #ff4d4d; color: white; border: none; border-radius: 5px; cursor: pointer; }
        h2, h3 { color: #ff4d4d; }
        ul { list-style: none; padding: 0; text-align: left; }
        li { background: #fff5f5; margin: 5px 0; padding: 8px; border-radius: 5px; font-size: 14px; }
    </style>
</head>
<body>
    <div class="box">
        <h2>❤️ Love Calculator ❤️</h2>
        <form method="POST">
            <input type="text" name="name1" placeholder="Your Name" required><br>
            <input type="text" name="name2" placeholder="Partner's Name" required><br><br>
            <button type="submit">Calculate Love</button>
        </form>
        {% if score is not none %}
            <h3>{{ name1 }} + {{ name2 }} = {{ score }}%</h3>
        {% endif %}
        
        {% if history %}
            <hr>
            <h4>Recent Matches (Saved)</h4>
            <ul>
                {% for row in history %}
                    <li><strong>{{ row[0] }}</strong> & <strong>{{ row[1] }}</strong>: {{ row[2] }}%</li>
                {% endfor %}
            </ul>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    name1 = ""
    name2 = ""
    
    with sqlite3.connect(DB_PATH) as conn:
        if request.method == "POST":
            name1 = request.form.get("name1", "").strip()
            name2 = request.form.get("name2", "").strip()
            combined = "".join(sorted([name1.lower(), name2.lower()]))
            hash_val = int(hashlib.sha256(combined.encode()).hexdigest(), 16)
            score = hash_val % 101
            
            # Save result to SQLite
            conn.execute("INSERT INTO matches (name1, name2, score) VALUES (?, ?, ?)", (name1, name2, score))
            conn.commit()
            
        # Fetch the last 5 saved calculations
        cursor = conn.execute("SELECT name1, name2, score FROM matches ORDER BY id DESC LIMIT 5")
        history = cursor.fetchall()

    return render_template_string(HTML_TEMPLATE, score=score, name1=name1, name2=name2, history=history)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)

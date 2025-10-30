from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
APP_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(APP_DIR, 'feedback.db')
FEEDBACK_FOLDER = os.path.join(APP_DIR, 'feedbacks')

def ensure_dirs():
    os.makedirs(FEEDBACK_FOLDER, exist_ok=True)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            message TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_feedback_file(name, message):
    # Timestamp format for filename: YYYY-MM-DD_HH-MM-SS
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_name = ''.join(c for c in (name or "Anonymous") if c.isalnum() or c in (' ', '-', '_')).strip()
    filename = f"feedback_{ts}_{safe_name[:30].replace(' ', '_')}.txt"
    path = os.path.join(FEEDBACK_FOLDER, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f"timestamp: {ts}\n")
        f.write(f"name: {name or 'Anonymous'}\n\n")
        f.write(message or "")
    return path

@app.route('/')
def index():
    # Read feedbacks from DB (most recent first)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, name, message, timestamp FROM feedback ORDER BY timestamp DESC')
    rows = c.fetchall()
    conn.close()

    # Additionally, we can list files saved in feedbacks folder for confirmation
    files = []
    for fname in sorted(os.listdir(FEEDBACK_FOLDER), reverse=True):
        if fname.endswith('.txt'):
            files.append(fname)
    return render_template('index.html', feedbacks=rows, files=files)

@app.route('/submit', methods=['POST'])
def submit_feedback():
    name = request.form.get('name', '').strip() or "Anonymous"
    message = request.form.get('message', '').strip()

    # Save to DB
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO feedback (name, message) VALUES (?, ?)', (name, message))
    conn.commit()
    conn.close()

    # Save to file
    file_path = save_feedback_file(name, message)

    # If AJAX call, return JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({"status": "ok", "file": os.path.basename(file_path)})

    return redirect(url_for('index'))

if __name__ == '__main__':
    ensure_dirs()
    init_db()
    app.run(host='0.0.0.0', port=5000)

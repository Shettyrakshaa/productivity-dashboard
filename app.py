from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from datetime import date

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('productivity.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER DEFAULT 0,
            created_date TEXT DEFAULT CURRENT_DATE
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            note_date TEXT DEFAULT CURRENT_DATE
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    today = str(date.today())
    conn = get_db()
    tasks = conn.execute('SELECT * FROM tasks WHERE created_date = ? ORDER BY id DESC', (today,)).fetchall()
    notes = conn.execute('SELECT * FROM notes WHERE note_date = ? ORDER BY id DESC', (today,)).fetchall()
    total = len(tasks)
    done = sum(1 for t in tasks if t['done'])
    conn.close()
    return render_template('index.html', tasks=tasks, notes=notes, total=total, done=done, today=today)

@app.route('/add_task', methods=['POST'])
def add_task():
    title = request.form['title']
    today = str(date.today())
    conn = get_db()
    conn.execute('INSERT INTO tasks (title, created_date) VALUES (?, ?)', (title, today))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/toggle_task/<int:task_id>')
def toggle_task(task_id):
    conn = get_db()
    task = conn.execute('SELECT done FROM tasks WHERE id = ?', (task_id,)).fetchone()
    new_status = 0 if task['done'] else 1
    conn.execute('UPDATE tasks SET done = ? WHERE id = ?', (new_status, task_id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete_task/<int:task_id>')
def delete_task(task_id):
    conn = get_db()
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/save_note', methods=['POST'])
def save_note():
    content = request.form['content']
    today = str(date.today())
    conn = get_db()
    conn.execute('INSERT INTO notes (content, note_date) VALUES (?, ?)', (content, today))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete_note/<int:note_id>')
def delete_note(note_id):
    conn = get_db()
    conn.execute('DELETE FROM notes WHERE id = ?', (note_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
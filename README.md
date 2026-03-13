# Focus — Productivity Dashboard

A clean productivity dashboard built with Python Flask and SQLite.

## Features
- To-do list with complete / delete (resets daily)
- Progress stats — tasks done today
- Pomodoro timer with Focus / Short break / Long break modes
- Daily notes journal

## Setup
```bash
pip install flask
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Tech Stack
- Python + Flask (backend)
- SQLite (database)
- Vanilla HTML/CSS/JS (frontend)

## Project Structure
```
productivity_dashboard/
├── app.py              # Flask routes and database logic
├── productivity.db     # Auto-created SQLite database
└── templates/
    └── index.html      # Full dashboard UI
```
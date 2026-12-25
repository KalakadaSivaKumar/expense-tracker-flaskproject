# Expense Tracker — Flask Project

A recreated Flask expense tracker starter project. It includes user registration/login, personal expense CRUD, category summaries, and an SQLite database.

## Features
- Register and log in securely (passwords are hashed).
- Add, edit, and delete personal expenses.
- Store title, amount, category, date, and optional notes.
- Dashboard with total spending, transaction count, and category totals.
- SQLite database created automatically on first run.
- Responsive HTML/CSS interface.

## Requirements
- Python 3.10 or newer

## Setup (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Open http://127.0.0.1:5000 in your browser and create an account.

## Setup (macOS/Linux)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

## Project structure

```text
expense_tracker_flask_project/
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── expenses.py
│   ├── models.py
│   ├── static/style.css
│   └── templates/
├── config.py
├── requirements.txt
├── run.py
└── README.md
```

## Notes
- This is a reconstructed version, not a recovered copy of the historical ZIP.
- Change `SECRET_KEY` using an environment variable before deploying.
- For production, disable Flask debug mode and use a production WSGI server.

# Superhero API

A Flask API for tracking heroes and their superpowers.

## Setup

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate it:
   - macOS/Linux: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Initialize database:
   ```bash
   export FLASK_APP=run.py
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   python app/seed.py
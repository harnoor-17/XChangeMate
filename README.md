
# XchangeMate

XChangeMate is a desktop GUI app (Tkinter) for Dynamic Currency Conversion and Transaction Fee Calculation.
This academic demo uses MySQL for persistence. Configure database in `config.ini.sample` and rename to `config.ini`.

## Setup
1. Install Python 3.13.
2. Create virtual env (recommended) and activate.
3. Install deps: `pip install -r requirements.txt`
4. Configure MySQL and run `init_db.sql` to create schema (or use provided script).
5. Copy `config.ini.sample` to `config.ini` and update DB credentials.
6. Run: `python main.py`

## Notes
- Uses exchangerate.host free API (no API key).
- Passwords hashed with bcrypt.
- For academic/demo use only.

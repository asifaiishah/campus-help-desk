# Campus Computer Lab Help Desk (CS-117 Open-Ended Lab)

Small help desk solution for a university computer lab. All data is fictional.

## Files
| File | Purpose |
|---|---|
| `index.html`, `style.css` | One-page help desk site |
| `devices_raw.csv` | Messy starter data |
| `devices_clean.csv`, `devices.db` | Cleaned data and SQLite database |
| `queries.sql` | Three queries for lab staff |
| `backup_estimator.py` | Backup size/time estimator |
| `report.md` | Report with design, evidence and plans |

## How to run
- Web page: `python -m http.server 8000`, then open http://localhost:8000
- Queries: open `devices.db` in DB Browser for SQLite and run `queries.sql`
- Estimator: `python backup_estimator.py`

Author: Asifa Ikram Shah, class 2K26-CS16.

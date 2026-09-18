# RESQ

Python web interface for **RESQ: Crisis and Disaster Web Application System Using Machine Learning for NGOs in Malaysia**.

The UI is a Flask + Jinja application. Flood-risk values come from a mock prediction service so a Random Forest API can be connected later.

## Run locally

```bash
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Routes

- `/` Home
- `/login` Login
- `/disaster-map` Prediction map
- `/report-emergency` Emergency report
- `/volunteer` Volunteer missions
- `/dashboard` NGO dashboard
- `/resources` Resource inventory
- `/notifications` Alerts
- `/profile` Profile
- `/about` About Us

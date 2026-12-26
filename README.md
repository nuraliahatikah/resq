# RESQ

RESQ is a crisis and disaster response application for NGOs and volunteers in Malaysia. It provides emergency reporting, flood-risk visualisation, volunteer mission coordination, and stock management.

## Features

- Public emergency reports and latest alerts
- Flood-risk map and date-specific prediction results
- NGO and volunteer registration
- Volunteer mission management
- Organization-level stock inventory and stock requests
- NGO dashboard and profile management
- Malaysia-time display for report and activity timestamps

## Technology

- **Backend:** Python, Flask, Jinja, SQLAlchemy
- **Database:** PostgreSQL
- **Prediction data:** `flood_district_predictions.csv`
- **Frontend prototype:** React, TypeScript, Vite, Leaflet

The Flask/Jinja application is the database-backed web application. The separate Vite React client currently uses local mock data and is intended as a frontend prototype.

## Requirements

- Python 3.10 or later
- PostgreSQL
- Node.js and npm (only needed for the React/Vite prototype)

## Run the Flask application

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install Python dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Link this checkout to your Neon project, provision the services declared in
   `neon.ts`, and pull the PostgreSQL and private object-storage credentials
   into `.env`:

   ```powershell
   neon link
   neon deploy
   neon env pull
   ```

   Keep `.env` private; it contains database and object-storage credentials and
   is ignored by Git. The Flask app uses `DATABASE_URL` through SQLAlchemy and
   stores emergency-report attachments in the private Neon `uploads` bucket.
   If object-storage variables are absent, local development falls back to
   `uploads/reports`.

4. Add a random Flask session key to `.env`:

   ```powershell
   $secret = python -c "import secrets; print(secrets.token_hex(32))"
   Add-Content .env "SECRET_KEY=$secret"
   ```

5. Create the database tables:

   ```powershell
   python init_db.py
   ```

6. Start the server:

   ```powershell
   python app.py
   ```

   Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Run the React/Vite prototype

From the project root:

```powershell
npm install
npm run dev
```

Use the local URL printed by Vite. To create a production build:

```powershell
npm run build
```

## Database-backed homepage counts

The Flask homepage reads organization and volunteer totals and emergency-report counts from PostgreSQL. Reports for “Today” use Malaysia time. Open flood reports are emergency reports whose type is Flood or Flash Flood and whose status is not Resolved or Closed.

Flood-risk predictions shown on the map are loaded from `flood_district_predictions.csv`; they are not stored in PostgreSQL.

## Main Flask routes

- `/` — Home and flood-risk map
- `/register` — Create an NGO or volunteer account
- `/login` — Sign in
- `/report-emergency` — Submit an emergency report
- `/disaster-map` — View flood-risk predictions
- `/volunteer` — Browse and manage missions
- `/dashboard` — NGO dashboard
- `/resources` — Organization stock inventory and requests
- `/notifications` — Alerts and messages
- `/profile` — Profile settings
- `/about` — About RESQ

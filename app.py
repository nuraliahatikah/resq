from __future__ import annotations

from flask import Flask, flash, jsonify, redirect, render_template, request, session, url_for

from data.mock_data import (
    FLOOD_TREND,
    KL_CENTER,
    LATEST_ALERTS,
    MALAYSIA_CENTER,
    PLACES,
    REPORTS_BY_STATE,
    RESOURCE_DISTRIBUTION,
)
from services.prediction_service import get_prediction_by_id, get_predictions
from store import store

app = Flask(__name__)
app.secret_key = "resq-malaysia-fyp-secret"


@app.context_processor
def inject_globals():
    return {
        "profile": store.profile,
        "user": store.user,
    }


@app.route("/")
def home():
    return render_template(
        "home.html",
        alerts=LATEST_ALERTS,
        predictions=get_predictions(),
        places=PLACES,
        center=MALAYSIA_CENTER,
        current="home",
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    role = request.form.get(
        "role",
        request.args.get("role", "volunteer")
    )

    error = None

    if request.method == "POST":
        email = (request.form.get("email") or "").strip()
        password = request.form.get("password") or ""
        role = request.form.get("role") or "volunteer"

        if not email or not password:
            error = "Email and password are required."

        elif "@" not in email:
            error = "Please enter a valid email address."

        elif len(password) < 6:
            error = "Password must be at least 6 characters."

        else:
            user = store.login(
                email,
                password,
                role
            )

            if user is None:
                error = "Invalid email or password."
            else:
                session["user_email"] = user["email"]
                session["role"] = user["role"]

                flash("Welcome back to RESQ")

                return redirect(
                    url_for(
                        "dashboard"
                        if role == "ngo"
                        else "volunteer"
                    )
                )

    return render_template(
        "login.html",
        role=role,
        error=error
    )


@app.route("/logout")
def logout():
    store.logout()
    session.clear()
    flash("You have been signed out")
    return redirect(url_for("login"))


@app.route("/disaster-map")
def disaster_map():
    selected_id = request.args.get("id", "kuala-krai")
    selected = get_prediction_by_id(selected_id) or get_predictions()[0]
    return render_template(
        "disaster_map.html",
        predictions=get_predictions(),
        places=PLACES,
        selected=selected,
        center=MALAYSIA_CENTER,
        current="map",
    )


@app.route("/report-emergency", methods=["GET", "POST"])
def report_emergency():
    form = {
        "full_name": "",
        "phone": "",
        "location": "",
        "disaster_type": "Flood",
        "description": "",
        "latitude": KL_CENTER[0],
        "longitude": KL_CENTER[1],
    }
    error = None
    if request.method == "POST":
        form.update(
            {
                "full_name": request.form.get("full_name", "").strip(),
                "phone": request.form.get("phone", "").strip(),
                "location": request.form.get("location", "").strip(),
                "disaster_type": request.form.get("disaster_type", "Flood"),
                "description": request.form.get("description", "").strip(),
                "latitude": float(request.form.get("latitude") or KL_CENTER[0]),
                "longitude": float(request.form.get("longitude") or KL_CENTER[1]),
            }
        )
        if not all([form["full_name"], form["phone"], form["location"], form["description"]]):
            error = "Please complete all required fields."
        else:
            store.add_report(form)
            flash("Emergency report submitted")
            return redirect(url_for("report_emergency"))
    return render_template(
        "report_emergency.html",
        form=form,
        error=error,
        predictions=get_predictions(),
        places=PLACES,
        center=MALAYSIA_CENTER,
        active="report",
        layout="public",
    )


@app.route("/volunteer", methods=["GET", "POST"])
def volunteer():
    if request.method == "POST":
        mission_id = request.form.get("mission_id")
        if mission_id and store.apply_mission(mission_id):
            flash("You have applied for this mission")
        else:
            flash("You have already applied for this mission")
        return redirect(url_for("volunteer", tab=request.form.get("tab", "available")))
    tab = request.args.get("tab", "available")
    missions = store.missions
    if tab == "mine":
        missions = [item for item in missions if item["id"] in store.applied_mission_ids]
    return render_template(
        "volunteer.html",
        missions=missions,
        applied=store.applied_mission_ids,
        tab=tab,
        current="volunteer",
    )


@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        reports_count=len(store.reports) + 84,
        request_count=23 + len(store.resource_requests),
        trend=FLOOD_TREND,
        by_state=REPORTS_BY_STATE,
        resources=RESOURCE_DISTRIBUTION,
        active="dashboard",
        layout="ngo",
    )


@app.route("/resources", methods=["GET", "POST"])
def resources():
    if request.method == "POST":
        item = request.form.get("item") or "Food Packs"
        notes = request.form.get("notes") or ""
        try:
            quantity = int(request.form.get("quantity") or "0")
        except ValueError:
            quantity = 0
        if quantity <= 0:
            flash("Please enter a valid quantity.")
        else:
            store.request_resources(item, quantity, notes)
            flash("Resource request submitted")
        return redirect(url_for("resources"))
    return render_template(
        "resources.html",
        inventory=store.inventory,
        requests=store.resource_requests,
        active="resources",
        layout="ngo",
    )


@app.route("/notifications")
def notifications():
    selected_id = request.args.get("id") or (store.notifications[0]["id"] if store.notifications else "")
    selected = store.mark_notification_read(selected_id) if selected_id else None
    return render_template(
        "notifications.html",
        notifications=store.notifications,
        selected=selected,
        active="messages",
        layout="ngo",
    )


@app.route("/profile", methods=["GET", "POST"])
def profile():
    error = None
    if request.method == "POST":
        action = request.form.get("action")
        if action == "profile":
            store.update_profile(
                {
                    "full_name": request.form.get("full_name", "").strip() or store.profile["full_name"],
                    "email": request.form.get("email", "").strip() or store.profile["email"],
                    "organization": request.form.get("organization", "").strip() or store.profile["organization"],
                    "phone": request.form.get("phone", "").strip() or store.profile["phone"],
                    "role_label": request.form.get("role_label", "").strip() or store.profile["role_label"],
                }
            )
            flash("Profile updated")
            return redirect(url_for("profile"))
        current = request.form.get("current_password") or ""
        new = request.form.get("new_password") or ""
        confirm = request.form.get("confirm_password") or ""
        if not current or not new or not confirm:
            error = "Please fill in all password fields."
        elif new != confirm:
            error = "New passwords do not match."
        elif len(new) < 8:
            error = "New password must be at least 8 characters."
        else:
            flash("Password updated")
            return redirect(url_for("profile"))
    return render_template("profile.html", error=error, active="settings", layout="ngo")


@app.route("/about")
def about():
    return render_template("about.html", current="about")


@app.route("/api/predictions")
def api_predictions():
    return jsonify(
        {
            "predictions": get_predictions(),
            "places": PLACES,
            "center": MALAYSIA_CENTER,
        }
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

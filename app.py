from __future__ import annotations
from datetime import datetime
from werkzeug.security import check_password_hash, generate_password_hash
import os
import requests
from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
    send_from_directory,
)

from werkzeug.utils import secure_filename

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
from models import User, ReportEmergency
from database import SessionLocal

app = Flask(__name__)
app.secret_key = "resq-malaysia-fyp-secret"

UPLOAD_FOLDER = os.path.join(
    app.root_path,
    "uploads",
    "reports",
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

ALLOWED_PHOTOS = {
    "jpg",
    "jpeg",
    "png",
    "webp",
}

ALLOWED_VIDEOS = {
    "mp4",
    "mov",
    "avi",
    "webm",
}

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


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        full_name = (request.form.get("full_name") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        phone = (request.form.get("phone") or "").strip()
        organization = (request.form.get("organization") or "").strip()
        role = (request.form.get("role") or "volunteer").strip()
        password = request.form.get("password") or ""
        confirm_password = request.form.get("confirm_password") or ""

        # Basic validation
        if not full_name or not email or not phone or not password:
            error = "Please fill in all required fields."

        elif "@" not in email:
            error = "Please enter a valid email address."

        elif len(password) < 8:
            error = "Password must be at least 8 characters."

        elif password != confirm_password:
            error = "Passwords do not match."

        elif role not in {"ngo", "volunteer"}:
            error = "Invalid account role."

        else:
            db = SessionLocal()

            try:
                # Check whether email already exists
                existing_user = (
                    db.query(User)
                    .filter(User.email == email)
                    .first()
                )

                if existing_user:
                    error = "An account with this email already exists."

                else:
                    if role == "ngo":
                        role_label = "NGO Coordinator"

                        if not organization:
                            organization = "NGO Malaysia"

                    else:
                        role_label = "Public Volunteer"

                        if not organization:
                            organization = "RESQ Volunteer Network"

                    new_user = User(
                    email=email,
                    password_hash=generate_password_hash(password),
                    role=role,
                    full_name=full_name,
                    phone=phone,
                    organization=organization,
                    role_label=role_label,
                    created_at=datetime.now(),
                )

                    db.add(new_user)
                    db.commit()

                    flash("Account created successfully. Please log in.")
                    return redirect(url_for("login", role=role))

            except Exception as e:
                db.rollback()
                app.logger.exception("Registration failed")
                error = f"Registration failed: {str(e)}"

            finally:
                db.close()

    return render_template("register.html", error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    role = request.form.get("role", request.args.get("role", "volunteer"))
    error = None

    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        role = request.form.get("role") or "volunteer"

        if not email or not password:
            error = "Email and password are required."

        elif "@" not in email:
            error = "Please enter a valid email address."

        else:
            db = SessionLocal()

            try:
                # Find registered user
                user = (
                    db.query(User)
                    .filter(User.email == email)
                    .first()
                )

                if not user:
                    error = "No account found with this email."

                elif not check_password_hash(
                    user.password_hash,
                    password
                ):
                    error = "Incorrect password."

                elif user.role != role:
                    error = "The selected account type does not match this account."

                else:
                    # Store logged-in user in session
                    session["user_id"] = user.id
                    session["email"] = user.email
                    session["role"] = user.role

                    # Update current application profile
                    store.profile.update(
                        {
                            "id": user.id,
                            "email": user.email,
                            "role": user.role,
                            "full_name": user.full_name,
                            "phone": user.phone,
                            "organization": user.organization,
                            "role_label": user.role_label,
                        }
                    )

                    store.user = dict(store.profile)

                    flash("Welcome back to RESQ")

                    if user.role == "ngo":
                        return redirect(url_for("dashboard"))
                    else:
                        return redirect(url_for("volunteer"))

            except Exception as e:
                db.rollback()
                app.logger.exception("Login failed")
                error = f"Login failed: {str(e)}"

            finally:
                db.close()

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
    selected_id = request.args.get("id", "kuala-lumpur")
    selected = get_prediction_by_id(selected_id) or get_predictions()[0]

    # Get real emergency reports from PostgreSQL
    emergency_reports = store.get_database_reports()

    return render_template(
        "disaster_map.html",
        predictions=get_predictions(),
        emergency_reports=emergency_reports,
        places=PLACES,
        selected=selected,
        center=MALAYSIA_CENTER,
        current="map",
    )

@app.route("/uploads/reports/<path:filename>")
def uploaded_report_file(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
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
                "full_name": request.form.get(
                    "full_name", ""
                ).strip(),

                "phone": request.form.get(
                    "phone", ""
                ).strip(),

                "location": request.form.get(
                    "location", ""
                ).strip(),

                "disaster_type": request.form.get(
                    "disaster_type", "Flood"
                ),

                "description": request.form.get(
                    "description", ""
                ).strip(),

                "latitude": KL_CENTER[0],
                "longitude": KL_CENTER[1],
            }
        )

        # Get uploaded files
        photo = request.files.get("photo")
        video = request.files.get("video")

        photo_path = None
        video_path = None

        # -------------------------
        # PHOTO UPLOAD
        # -------------------------
        if photo and photo.filename:
            filename = secure_filename(photo.filename)

            extension = (
                filename.rsplit(".", 1)[-1].lower()
                if "." in filename
                else ""
            )

            if extension not in ALLOWED_PHOTOS:
                error = (
                    "Invalid photo format. "
                    "Use JPG, JPEG, PNG or WEBP."
                )
            else:
                photo_filename = (
                    f"photo_{os.urandom(8).hex()}.{extension}"
                )

                photo.save(
                    os.path.join(
                        app.config["UPLOAD_FOLDER"],
                        photo_filename,
                    )
                )

                photo_path = photo_filename

        # -------------------------
        # VIDEO UPLOAD
        # -------------------------
        if video and video.filename and not error:
            filename = secure_filename(video.filename)

            extension = (
                filename.rsplit(".", 1)[-1].lower()
                if "." in filename
                else ""
            )

            if extension not in ALLOWED_VIDEOS:
                error = (
                    "Invalid video format. "
                    "Use MP4, MOV, AVI or WEBM."
                )
            else:
                video_filename = (
                    f"video_{os.urandom(8).hex()}.{extension}"
                )

                video.save(
                    os.path.join(
                        app.config["UPLOAD_FOLDER"],
                        video_filename,
                    )
                )

                video_path = video_filename

        # -------------------------
        # REQUIRED FIELD VALIDATION
        # -------------------------
        if not all(
            [
                form["full_name"],
                form["phone"],
                form["location"],
                form["description"],
            ]
        ):
            error = "Please complete all required fields."

        # -------------------------
        # AUTOMATIC LOCATION DETECTION
        # -------------------------
        if not error:
            latitude, longitude = geocode_location(
                form["location"]
            )

            if latitude is None or longitude is None:
                error = (
                    "Location could not be found. "
                    "Please enter a specific Malaysian location, "
                    "for example: Ipoh, Perak."
                )
            else:
                form["latitude"] = latitude
                form["longitude"] = longitude

        # -------------------------
        # SAVE REPORT
        # -------------------------
        if not error:
            form["photo_path"] = photo_path
            form["video_path"] = video_path

            store.add_report(form)

            flash("Emergency report submitted")

            return redirect(
                url_for("report_emergency")
            )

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


def geocode_location(location):
    """
    Convert a Malaysian location name into latitude and longitude
    using OpenStreetMap Nominatim.
    """
    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={
                "q": f"{location}, Malaysia",
                "format": "jsonv2",
                "limit": 1,
                "countrycodes": "my",
            },
            headers={
                "User-Agent": "RESQ-Malaysia-FYP/1.0"
            },
            timeout=10,
        )

        response.raise_for_status()

        results = response.json()

        if not results:
            return None, None

        latitude = float(results[0]["lat"])
        longitude = float(results[0]["lon"])

        return latitude, longitude

    except requests.RequestException:
        app.logger.exception("Geocoding request failed")
        return None, None
    except (ValueError, TypeError):
        app.logger.exception("Invalid geocoding response")
        return None, None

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
    reports = store.get_database_reports()

    return render_template(
        "dashboard.html",
        reports_count=len(reports),
        reports=reports,
        request_count=0,
        trend=FLOOD_TREND,
        by_state=store.get_reports_by_state(),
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

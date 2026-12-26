from __future__ import annotations

import json
from io import BytesIO
from xml.sax.saxutils import escape

from flask import abort, send_file
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image as RLImage
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from datetime import datetime, timedelta
import math
from sqlalchemy import func
from werkzeug.security import check_password_hash, generate_password_hash
import os
import requests
from flask import (
    Flask,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from werkzeug.utils import secure_filename

from models import (
    User,
    ReportEmergency,
    Mission,
    MissionApplication,
    ResourceRequest,
    InventoryItem,
    Notification,
    Facility,
)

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
from services.object_storage import (
    read_report_upload,
    save_report_upload,
    send_report_upload,
)
from store import store
from database import SessionLocal
from resq_time import MALAYSIA_TZ, UTC, format_malaysia

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY is not configured")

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

def create_user_notifications(
    db,
    recipient_ids,
    kind,
    title,
    location="RESQ",
    description=""
):
    """Create one notification for each unique recipient."""

    for recipient_id in set(recipient_ids):
        if recipient_id:
            db.add(Notification(
                user_id=recipient_id,
                kind=kind,
                title=title,
                location=location,
                description=description,
                unread=True,
            ))


def get_admin_ngo_ids(db):
    """Get all Admin and NGO account IDs."""

    return [
        user_id
        for (user_id,) in db.query(User.id).filter(
            User.role.in_(["admin", "ngo"])
        ).all()
    ]

@app.context_processor
def inject_globals():
    return {
        "profile": store.profile,
        "user": store.user,
        "format_malaysia": format_malaysia,
    }

 
@app.route("/")
def home():
    reports = store.reports
    predictions = get_predictions()

    malaysia_today = datetime.now(MALAYSIA_TZ).replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0,
    )
    today_start_utc = malaysia_today.astimezone(UTC).replace(tzinfo=None)
    tomorrow_start_utc = (
        malaysia_today + timedelta(days=1)
    ).astimezone(UTC).replace(tzinfo=None)

    with SessionLocal() as db:
        ngo_count = (
            db.query(
                func.count(
                    func.distinct(func.lower(func.trim(User.organization)))
                )
            )
            .filter(
                User.role == "ngo",
                User.organization.is_not(None),
                func.trim(User.organization) != "",
            )
            .scalar()
            or 0
        )
        volunteer_count = (
            db.query(User).filter(User.role == "volunteer").count()
        )
        active_flood_count = (
            db.query(ReportEmergency)
            .filter(
                func.lower(func.trim(ReportEmergency.disaster_type)).in_(
                    ("flood", "flash flood")
                ),
                func.lower(func.trim(ReportEmergency.status)).notin_(
                    ("resolved", "closed")
                ),
            )
            .count()
        )
        reports_today_count = (
            db.query(ReportEmergency)
            .filter(
                ReportEmergency.created_at >= today_start_utc,
                ReportEmergency.created_at < tomorrow_start_utc,
            )
            .count()
        )

    return render_template(
        "home.html",
        alerts=reports,
        predictions=predictions,
        places=PLACES,
        reports=reports,
        reports_count=reports_today_count,
        active_flood_count=active_flood_count,
        ngo_count=ngo_count,
        volunteer_count=volunteer_count,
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
        address = (request.form.get("address") or "").strip()
        organization = (request.form.get("organization") or "").strip()
        role = (request.form.get("role") or "volunteer").strip()
        password = request.form.get("password") or ""
        confirm_password = request.form.get("confirm_password") or ""

        # Basic validation
        if not full_name or not email or not phone or not password:
             error = "Please fill in all required fields."

        elif role == "volunteer" and not address:
             error = "Please enter your address so we can find nearby volunteer missions."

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
                    address=address,
                    organization=organization,
                    role_label=role_label,
                    created_at=datetime.utcnow(),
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
                        "address": user.address,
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
    selected_date = request.args.get(
        "date", "2027-01-01"
    )

    try:
        predictions = get_predictions(selected_date)
    except (ValueError, TypeError):
        selected_date = "2027-01-01"
        predictions = get_predictions(selected_date)

    selected_id = request.args.get(
        "id", "kuala-lumpur"
    )

    selected = get_prediction_by_id(
        selected_id, selected_date
    )

    if selected is None and predictions:
        selected = predictions[0]

    emergency_reports = store.reports

    return render_template(
        "disaster_map.html",
        predictions=predictions,
        emergency_reports=emergency_reports,
        places=PLACES,
        selected=selected,
        selected_date=selected_date,
        center=MALAYSIA_CENTER,
        current="map",
    )

@app.route("/nearby-assistance")
def nearby_assistance():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") not in {"ngo", "volunteer"}:
        flash("You are not authorized to access this page.")
        return redirect(url_for("dashboard"))

    return render_template(
        "nearby_assistance.html",
        places=PLACES,
        center=MALAYSIA_CENTER,
        current="nearby"
    )

@app.route("/api/nearby-assistance/missions")
def nearby_assistance_missions():

    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    if session.get("role") not in {"ngo", "volunteer"}:
        return jsonify({"error": "Forbidden"}), 403

    with SessionLocal() as db:

        missions = (
            db.query(Mission)
            .filter(
                Mission.latitude.isnot(None),
                Mission.longitude.isnot(None)
            )
            .order_by(Mission.created_at.desc())
            .all()
        )

        results = []

        for mission in missions:

            results.append({
                "id": mission.id,
                "name": mission.title,
                "type": "mission",
                "latitude": mission.latitude,
                "longitude": mission.longitude,
                "location": mission.location,
                "organization": mission.organization,
                "task": mission.task,
                "mission_date": mission.mission_date,
                "capacity": mission.capacity,
                "status": mission.status
            })

    return jsonify({
        "total": len(results),
        "missions": results
    })


@app.route("/api/nearby-assistance/hospitals")
def nearby_assistance_hospitals():

    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    if session.get("role") not in {"ngo", "volunteer"}:
        return jsonify({"error": "Forbidden"}), 403

    with SessionLocal() as db:

        hospitals = (
            db.query(Facility)
            .filter(
                Facility.facility_type == "hospital",
                Facility.latitude.isnot(None),
                Facility.longitude.isnot(None)
            )
            .order_by(Facility.state, Facility.name)
            .all()
        )

        results = []

        for hospital in hospitals:
            results.append({
                "id": hospital.id,
                "name": hospital.name,
                "type": "hospital",
                "state": hospital.state,
                "district": hospital.district,
                "address": hospital.address,
                "phone": hospital.phone,
                "latitude": hospital.latitude,
                "longitude": hospital.longitude,
                "status": hospital.status
            })

    return jsonify({
        "total": len(results),
        "hospitals": results
    })


@app.route("/api/nearby-assistance/facilities")
def nearby_assistance_facilities():

    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    if session.get("role") not in {"ngo", "volunteer"}:
        return jsonify({"error": "Forbidden"}), 403

    with SessionLocal() as db:

        facilities = (
            db.query(Facility)
            .filter(
                Facility.latitude.isnot(None),
                Facility.longitude.isnot(None),
                Facility.facility_type.in_([
                    "hospital",
                    "clinic"
                ])
            )
            .order_by(Facility.name.asc())
            .all()
        )

        results = []

        for facility in facilities:

            results.append({
                "id": facility.id,
                "external_id": facility.external_id,
                "name": facility.name,
                "type": facility.facility_type,
                "state": facility.state,
                "district": facility.district,
                "address": facility.address,
                "phone": facility.phone,
                "latitude": facility.latitude,
                "longitude": facility.longitude,
                "status": facility.status
            })

    return jsonify({
        "total": len(results),
        "facilities": results
    })

@app.route("/uploads/reports/<path:filename>")
def uploaded_report_file(filename):
    return send_report_upload(
        filename,
        app.config["UPLOAD_FOLDER"],
    )



@app.route("/dashboard/reports/<int:report_id>/media/<media_type>")
def view_report_media(report_id, media_type):

    # Only logged-in NGO users can view emergency report media
    if "user_id" not in session:
        abort(401)

    if session.get("role") != "ngo":
        abort(403)

    if media_type not in {"photo", "video"}:
        abort(404)

    with SessionLocal() as db:

        report = db.get(ReportEmergency, report_id)

        if not report:
            abort(404)

        # Get the requested photo or video
        if media_type == "photo":

            photo_paths = []

            if report.photo_path:
                try:
                    stored_photos = json.loads(report.photo_path)

                    if isinstance(stored_photos, list):
                        photo_paths = stored_photos
                    else:
                        photo_paths = [report.photo_path]

                except (json.JSONDecodeError, TypeError):
                    # Support older single-photo records
                    photo_paths = [report.photo_path]

            photo_index = request.args.get(
                "index", 0, type=int
            )

            if photo_index < 0 or photo_index >= len(photo_paths):
                abort(404)

            filename = photo_paths[photo_index]

        else:
            filename = report.video_path

        if not filename:
            abort(404)

        # Serve the requested media file
        return send_report_upload(
            filename,
            app.config["UPLOAD_FOLDER"],
            as_attachment=False,
        )


@app.route("/dashboard/reports/<int:report_id>/pdf")
def emergency_report_pdf(report_id):

    # Require login
    if "user_id" not in session:
        abort(401)

    # NGO/Admin authorization
    if session.get("role") not in {"ngo", "admin"}:
        abort(403)

    # Retrieve report from PostgreSQL
    with SessionLocal() as db:
        report = db.get(ReportEmergency, report_id)

        if not report:
            abort(404)

        report_data = {
            "id": report.id,
            "full_name": report.full_name,
            "phone": report.phone,
            "location": report.location,
            "disaster_type": report.disaster_type,
            "description": report.description,
            "photo_path": report.photo_path,
            "video_path": report.video_path,
            "latitude": report.latitude,
            "longitude": report.longitude,
            "status": report.status,
            "created_at": report.created_at,
        }

    # Create PDF in memory
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=16 * mm,
        leftMargin=16 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=f"RESQ Emergency Report #{report_id}",
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="EmergencyTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1769E8"),
        spaceAfter=8,
    ))

    styles.add(ParagraphStyle(
        name="EmergencySection",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#1769E8"),
        spaceBefore=12,
        spaceAfter=8,
    ))

    def safe_text(value):
        return escape(str(value if value is not None else "Not provided"))

    story = [
        Paragraph("RESQ", styles["EmergencyTitle"]),
        Paragraph(
            "Emergency Incident Report",
            styles["Heading2"],
        ),
        Paragraph(
            f"Report Reference: #{report_data['id']}",
            styles["BodyText"],
        ),
        Spacer(1, 8 * mm),
    ]

    # Report information
    details = [
        ["Report ID", f"#{report_data['id']}"],
        ["Reporter Name", report_data["full_name"]],
        ["Phone Number", report_data["phone"]],
        ["Location", report_data["location"]],
        ["Disaster Type", report_data["disaster_type"]],
        ["Description", report_data["description"]],
        ["Latitude", report_data["latitude"]],
        ["Longitude", report_data["longitude"]],
        ["Status", report_data["status"]],
        [
            "Submission Date",
            format_malaysia(
                report_data["created_at"],
                "%d %B %Y, %I:%M %p",
            ) if report_data["created_at"]
            else "Not available",
        ],
    ]

    details_table = Table(
        [
            [
                Paragraph(
                    f"<b>{safe_text(label)}</b>",
                    styles["BodyText"],
                ),
                Paragraph(
                    safe_text(value),
                    styles["BodyText"],
                ),
            ]
            for label, value in details
        ],
        colWidths=[42 * mm, 130 * mm],
    )

    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1),
         colors.HexColor("#EFF6FF")),
        ("GRID", (0, 0), (-1, -1),
         0.5, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(details_table)

    # Uploaded video reference
    if report_data["video_path"]:
        story.extend([
            Spacer(1, 5 * mm),
            Paragraph(
                "<b>Uploaded Video:</b> "
                + safe_text(report_data["video_path"]),
                styles["BodyText"],
            ),
        ])

    # Retrieve all uploaded photos
    photo_paths = []

    if report_data["photo_path"]:
        try:
            stored_photos = json.loads(
                report_data["photo_path"]
            )

            if isinstance(stored_photos, list):
                photo_paths = stored_photos
            else:
                photo_paths = [report_data["photo_path"]]

        except (json.JSONDecodeError, TypeError):
            # Older single-photo records
            photo_paths = [report_data["photo_path"]]

    story.extend([
        Spacer(1, 10 * mm),
        Paragraph(
            "Photographic Evidence",
            styles["EmergencySection"],
        ),
    ])

    if not photo_paths:
        story.append(
            Paragraph(
                "No photos were uploaded for this report.",
                styles["BodyText"],
            )
        )

    # Embed every photo in the PDF
    for index, filename in enumerate(photo_paths, start=1):

        # Prevent directory traversal
        filename = os.path.basename(filename)

        photo_data = read_report_upload(
            filename,
            app.config["UPLOAD_FOLDER"],
        )
        if photo_data is None:
            story.append(
                Paragraph(
                    f"Photo {index}: File unavailable",
                    styles["BodyText"],
                )
            )
            continue

        try:
            photo_content, _content_type = photo_data
            image_reader = ImageReader(BytesIO(photo_content))
            image_width, image_height = image_reader.getSize()

            max_width = 170 * mm
            max_height = 220 * mm

            scale = min(
                max_width / image_width,
                max_height / image_height,
                1,
            )

            display_width = image_width * scale
            display_height = image_height * scale

            story.extend([
                Spacer(1, 4 * mm),
                Paragraph(
                    f"Photo {index} of {len(photo_paths)}",
                    styles["Heading3"],
                ),
                RLImage(
                    BytesIO(photo_content),
                    width=display_width,
                    height=display_height,
                ),
                Spacer(1, 8 * mm),
            ])

        except Exception:
            story.append(
                Paragraph(
                    f"Photo {index}: Unable to embed image.",
                    styles["BodyText"],
                )
            )

    # Generate PDF
    doc.build(story)

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=(
            f"RESQ_Emergency_Report_{report_id}.pdf"
        ),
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

        

        # -------------------------
        # GET UPLOADED FILES
        # -------------------------
        photo_files = request.files.getlist("photo")
        video = request.files.get("video")

        photo_paths = []
        photo_path = None
        video_path = None

        # -------------------------
        # PHOTO UPLOAD - MAXIMUM 5
        # -------------------------
        selected_photos = [
            photo for photo in photo_files
            if photo and photo.filename
        ]

        if len(selected_photos) > 5:
            error = "You can upload a maximum of 5 photos."

        # Validate all photos first
        if not error:
            for photo in selected_photos:
                filename = secure_filename(photo.filename)
                extension = (
                    filename.rsplit(".", 1)[-1].lower()
                    if "." in filename else ""
                )

                if extension not in ALLOWED_PHOTOS:
                    error = (
                        "Invalid photo format. "
                        "Use JPG, JPEG, PNG or WEBP."
                    )
                    break

        # Save photos
        if not error:
            for photo in selected_photos:
                filename = secure_filename(photo.filename)
                extension = filename.rsplit(".", 1)[-1].lower()

                photo_filename = (
                    f"photo_{os.urandom(8).hex()}.{extension}"
                )

                photo_paths.append(
                    save_report_upload(photo, photo_filename)
                )

            photo_path = (
                json.dumps(photo_paths)
                if photo_paths else None
            )

        # -------------------------
        # VIDEO UPLOAD
        # -------------------------
        if video and video.filename and not error:
            filename = secure_filename(video.filename)

            extension = (
                filename.rsplit(".", 1)[-1].lower()
                if "." in filename else ""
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

                video_path = save_report_upload(
                    video,
                    video_filename,
                )

        # -------------------------
        # REQUIRED FIELD VALIDATION
        # -------------------------
        if not all([
            form["full_name"],
            form["phone"],
            form["location"],
            form["description"],
        ]):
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

@app.route("/api/geocode-location", methods=["POST"])
def api_geocode_location():
    data = request.get_json(silent=True) or {}
    location = (data.get("location") or "").strip()

    if len(location) < 3:
        return jsonify({
            "success": False,
            "message": "Please enter a more specific location."
        }), 400

    latitude, longitude = geocode_location(location)

    if latitude is None or longitude is None:
        return jsonify({
            "success": False,
            "message": (
                "Location not found. Try adding the town, "
                "state, or Malaysia."
            )
        }), 404

    return jsonify({
        "success": True,
        "latitude": latitude,
        "longitude": longitude,
        "attribution": "Â© OpenStreetMap contributors"
    })

@app.route("/volunteer", methods=["GET", "POST"])
def volunteer():
    if "user_id" not in session:
        flash("Please log in to continue.")
        return redirect(url_for("login"))

    role = session.get("role")
    user_id = int(session["user_id"])

    if role not in {"ngo", "volunteer"}:
        flash("You are not authorized to access this page.")
        return redirect(url_for("login"))

    if request.method == "POST":
        with SessionLocal() as db:
            if role == "ngo":
                action = request.form.get("action")

                if action in {"approve_application", "reject_application"}:
                    try:
                        application_id = int(
                            request.form.get("application_id") or 0
                        )
                    except (TypeError, ValueError):
                        application_id = 0

                    application = db.get(
                        MissionApplication, application_id
                    )

                    mission = (
                        db.get(Mission, application.mission_id)
                        if application else None
                    )

                    if not application or not mission:
                        flash("Application or mission not found.")

                    elif mission.created_by != user_id:
                        flash(
                            "You cannot review applications for this mission."
                        )

                    elif application.status not in {"Applied", "Pending"}:
                        flash("This application has already been reviewed.")

                    else:
                        if action == "approve_application":
                            approved_count = (
                                db.query(MissionApplication)
                                .filter_by(
                                    mission_id=mission.id,
                                    status="Approved",
                                )
                                .count()
                            )

                            if approved_count >= mission.capacity:
                                flash(
                                    "This mission has no remaining volunteer slots."
                                )
                                return redirect(url_for("volunteer"))

                            application.status = "Approved"

                            db.add(Notification(
                                user_id=application.volunteer_id,
                                kind="application",
                                title="Mission Application Approved",
                                location=mission.location,
                                description=(
                                    f"Your application for '{mission.title}' "
                                    "has been approved by the NGO Coordinator."
                                ),
                                unread=True,
                            ))

                            flash("Volunteer application approved!")

                        else:
                            application.status = "Rejected"

                            db.add(Notification(
                                user_id=application.volunteer_id,
                                kind="application",
                                title="Mission Application Rejected",
                                location=mission.location,
                                description=(
                                    f"Your application for '{mission.title}' "
                                    "has been rejected by the NGO Coordinator."
                                ),
                                unread=True,
                            ))

                            flash("Volunteer application rejected!")

                        db.commit()

                    return redirect(url_for("volunteer"))
                
                if action == "create":
                    organization = (
                        request.form.get("organization") or ""
                    ).strip()
                    title = (request.form.get("title") or "").strip()
                    location = (request.form.get("location") or "").strip()
                    latitude = request.form.get("latitude", type=float)
                    longitude = request.form.get("longitude", type=float)
                    task = (request.form.get("task") or "").strip()
                    mission_date = (request.form.get("mission_date") or "").strip()

                    try:
                        capacity = int(request.form.get("capacity") or 0)
                    except ValueError:
                        capacity = 0

                    if not all([title, location, task, mission_date, organization]):
                        flash("Please complete all mission fields, including Organized by.")
                    elif capacity < 1:
                        flash("Volunteer capacity must be at least 1.")
                    else:
                        user = db.get(User, user_id)
                        mission = Mission(
                        title=title,
                        location=location,
                        latitude=latitude,
                        longitude=longitude,
                        task=task,
                        mission_date=mission_date,
                        capacity=capacity,
                        organization=organization,
                        created_by=user_id,
                    )
                        db.add(mission)
                        db.commit()
                        flash("Mission created successfully!")

                elif action == "edit":
                    try:
                        mission_id = int(
                            request.form.get("mission_id") or 0
                        )
                        capacity = int(
                            request.form.get("capacity") or 0
                        )
                    except ValueError:
                        mission_id = 0
                        capacity = 0

                    mission = db.get(Mission, mission_id)

                    if not mission or mission.created_by != user_id:
                        flash("You cannot edit this mission.")

                    else:
                        title = (
                            request.form.get("title") or ""
                        ).strip()

                        organization = (
                            request.form.get("organization") or ""
                        ).strip()

                        location = (
                            request.form.get("location") or ""
                        ).strip()

                        latitude = request.form.get(
                            "latitude", type=float
                        )

                        longitude = request.form.get(
                            "longitude", type=float
                        )

                        task = (
                            request.form.get("task") or ""
                        ).strip()

                        mission_date = (
                            request.form.get("mission_date") or ""
                        ).strip()

                        if not all([
                            title,
                            organization,
                            location,
                            task,
                            mission_date
                        ]):
                            flash("Please complete all mission fields.")

                        elif capacity < 1:
                            flash("Volunteer capacity must be at least 1.")

                        elif (latitude is None) != (longitude is None):
                            flash("Please provide both latitude and longitude.")

                        else:
                            if latitude is None:
                                latitude, longitude = geocode_location(
                                    location
                                )

                            mission.title = title
                            mission.organization = organization
                            mission.location = location
                            mission.latitude = latitude
                            mission.longitude = longitude
                            mission.task = task
                            mission.mission_date = mission_date
                            mission.capacity = capacity

                            db.commit()

                            flash("Mission updated successfully!")

                
                elif action == "delete":
                    try:
                        mission_id = int(request.form.get("mission_id") or 0)
                    except ValueError:
                        mission_id = 0

                    mission = db.get(Mission, mission_id)

                    if not mission or mission.created_by != user_id:
                        flash("You cannot delete this mission.")
                    else:
                        db.query(MissionApplication).filter_by(
                            mission_id=mission_id
                        ).delete(synchronize_session=False)

                        db.delete(mission)
                        db.commit()
                        flash("Mission deleted successfully!")

                return redirect(url_for("volunteer"))

            if role == "volunteer":
                if request.form.get("action") == "apply":
                    try:
                        mission_id = int(
                            request.form.get("mission_id") or 0
                        )
                    except ValueError:
                        mission_id = 0

                    mission = db.get(Mission, mission_id)

                    if not mission or mission.status != "Available":
                        flash("This mission is no longer available.")
                    else:
                        existing = db.query(MissionApplication).filter_by(
                            mission_id=mission_id,
                            volunteer_id=user_id,
                        ).first()

                        applicant_count = db.query(
                            MissionApplication
                        ).filter_by(
                            mission_id=mission_id,
                            status="Applied",
                        ).count()

                        if existing:
                            flash("You have already applied for this mission.")
                        elif applicant_count >= mission.capacity:
                            flash("This mission has reached its volunteer capacity.")
                        else:
                            new_application = MissionApplication(
                                mission_id=mission_id,
                                volunteer_id=user_id,
                                status="Applied",
                            )

                            db.add(new_application)

                            # Notify the NGO that created this mission and all admins
                            recipient_ids = get_admin_ngo_ids(db)
                            recipient_ids.append(mission.created_by)

                            volunteer = db.get(User, user_id)

                            create_user_notifications(
                                db=db,
                                recipient_ids=recipient_ids,
                                kind="application",
                                title="New Volunteer Application",
                                location=mission.location,
                                description=(
                                    f"{volunteer.full_name if volunteer else 'A volunteer'} "
                                    f"has applied to join '{mission.title}'. "
                                    "Please review the application."
                                ),
                            )

                            db.commit()

                            flash("You have applied for this mission!")
                            

                return redirect(
                    url_for(
                        "volunteer",
                        tab=request.form.get("tab", "available"),
                    )
                )

    tab = request.args.get("tab", "available")

    with SessionLocal() as db:
        if role == "ngo":
            db_missions = (
                db.query(Mission)
                .filter_by(created_by=user_id)
                .order_by(Mission.created_at.desc())
                .all()
            )
        else:
            db_missions = (
                db.query(Mission)
                .filter_by(status="Available")
                .order_by(Mission.created_at.desc())
                .all()
            )

        applications = (
            db.query(MissionApplication, User)
            .join(User, User.id == MissionApplication.volunteer_id)
            .all()
        )

        applicants_by_mission = {}

        for application, applicant_user in applications:
            applicants_by_mission.setdefault(
                application.mission_id, []
            ).append({
                "id": application.id,
                "name": applicant_user.full_name,
                "email": applicant_user.email,
                "phone": applicant_user.phone,
                "organization": applicant_user.organization,
                "status": application.status,
                "applied_at": application.applied_at,
            })

        applied_ids = {
            application.mission_id
            for application, applicant_user in applications
            if applicant_user.id == user_id
            and application.status == "Approved"
        }

        # Browser coordinates are supplied after the volunteer
        # grants location permission.
        volunteer_lat = request.args.get("lat", type=float)
        volunteer_lon = request.args.get("lon", type=float)

        if (
            volunteer_lat is not None
            and volunteer_lon is not None
            and -90 <= volunteer_lat <= 90
            and -180 <= volunteer_lon <= 180
        ):
            location_available = True
        else:
            volunteer_lat = None
            volunteer_lon = None
            location_available = False

        missions = []

        for mission in db_missions:
            applicant_list = applicants_by_mission.get(
                mission.id, []
            )

            filled = sum(
                1 for applicant in applicant_list
                if applicant["status"] == "Approved"
            )

            if role == "volunteer" and tab == "mine":
                if mission.id not in applied_ids:
                    continue

            distance_km = None

            if (
                location_available
                and mission.latitude is not None
                and mission.longitude is not None
                and -90 <= mission.latitude <= 90
                and -180 <= mission.longitude <= 180
            ):
                lat1 = math.radians(volunteer_lat)
                lon1 = math.radians(volunteer_lon)
                lat2 = math.radians(mission.latitude)
                lon2 = math.radians(mission.longitude)

                delta_lat = lat2 - lat1
                delta_lon = lon2 - lon1

                haversine_a = (
                    math.sin(delta_lat / 2) ** 2
                    + math.cos(lat1)
                    * math.cos(lat2)
                    * math.sin(delta_lon / 2) ** 2
                )

                haversine_a = min(1.0, max(0.0, haversine_a))

                distance_km = (
                    6371
                    * 2
                    * math.asin(math.sqrt(haversine_a))
                )

            missions.append({
                "id": mission.id,
                "title": mission.title,
                "location": mission.location,
                "latitude": mission.latitude,
                "longitude": mission.longitude,
                "task": mission.task,
                "date": mission.mission_date,
                "capacity": mission.capacity,
                "organization": mission.organization,
                "status": mission.status,
                "filled": filled,
                "applicants": applicant_list,
                "distance_km": (
                    round(distance_km, 1)
                    if distance_km is not None
                    else None
                ),
            })

        # Missions with known distances appear first, nearest first.
        # Missions without coordinates remain visible afterward.
        if role == "volunteer" and location_available:
            missions.sort(
                key=lambda item: (
                    item["distance_km"] is None,
                    (
                        item["distance_km"]
                        if item["distance_km"] is not None
                        else float("inf")
                    ),
                )
            )

    return render_template(
        "volunteer.html",
        missions=missions,
        applied=applied_ids,
        applicants_by_mission=applicants_by_mission,
        tab=tab,
        role=role,
        current="volunteer",
    )


@app.route("/volunteer/mission/<int:mission_id>/pdf")
def mission_pdf(mission_id):
    if "user_id" not in session:
        flash("Please log in to continue.")
        return redirect(url_for("login"))

    role = session.get("role")
    user_id = int(session["user_id"])

    if role not in {"ngo", "volunteer"}:
        abort(403)

    with SessionLocal() as db:
        mission = db.get(Mission, mission_id)

        if not mission:
            abort(404)

        # NGO coordinators may only export their own missions.
        if role == "ngo" and mission.created_by != user_id:
            abort(403)

        # Volunteers may export only missions they applied for.
        if role == "volunteer":
            application = db.query(MissionApplication).filter_by(
                mission_id=mission_id,
                volunteer_id=user_id,
            ).first()

            if not application:
                abort(403)

        applicants = (
            db.query(MissionApplication, User)
            .join(User, User.id == MissionApplication.volunteer_id)
            .filter(MissionApplication.mission_id == mission_id)
            .order_by(MissionApplication.applied_at.asc())
            .all()
        )

        # The NGO PDF contains every applicant.
        # A volunteer PDF contains only that volunteer's application.
        if role == "volunteer":
            applicants = [
                (application, user)
                for application, user in applicants
                if user.id == user_id
            ]

        mission_data = {
            "title": mission.title,
            "location": mission.location,
            "task": mission.task,
            "date": mission.mission_date,
            "capacity": mission.capacity,
            "organization": mission.organization or "NGO Malaysia",
            "status": mission.status,
        }

        applicant_data = [
            {
                "name": user.full_name or "Not provided",
                "email": user.email or "Not provided",
                "phone": user.phone or "Not provided",
                "organization": user.organization or "Not provided",
                "status": application.status,
                "applied_at": (
                    format_malaysia(
                        application.applied_at,
                        "%d %B %Y, %I:%M %p",
                    )
                    if application.applied_at else "Not available"
                ),
            }
            for application, user in applicants
        ]

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=16 * mm,
        leftMargin=16 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=f"RESQ Mission - {mission_data['title']}",
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="ResqTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1769E8"),
        spaceAfter=12,
    ))

    story = [
        Paragraph("RESQ", styles["ResqTitle"]),
        Paragraph("Mission Details & Applications", styles["Heading2"]),
        Spacer(1, 6 * mm),
    ]

    def safe_text(value):
        return escape(str(value or "Not provided"))

    details = [
        ["Mission", mission_data["title"]],
        ["Organized by", mission_data["organization"]],
        ["Location", mission_data["location"]],
        ["Task / Description", mission_data["task"]],
        ["Date", mission_data["date"]],
        ["Volunteer Capacity", str(mission_data["capacity"])],
        ["Status", mission_data["status"]],
    ]

    details_table = Table(
        [
            [
                Paragraph(f"<b>{safe_text(label)}</b>", styles["BodyText"]),
                Paragraph(safe_text(value), styles["BodyText"]),
            ]
            for label, value in details
        ],
        colWidths=[42 * mm, 130 * mm],
        repeatRows=0,
    )
    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EFF6FF")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    story.extend([
        details_table,
        Spacer(1, 8 * mm),
        Paragraph(
            "Applicant Details"
            if role == "ngo"
            else "My Application",
            styles["Heading2"],
        ),
        Paragraph(
            f"Total applicants: {len(applicant_data)}"
            if role == "ngo"
            else "Your submitted application details",
            styles["BodyText"],
        ),
        Spacer(1, 3 * mm),
    ])

    if role == "ngo":
        applicant_rows = [[
            "Name", "Email", "Phone",
            "Organization", "Status", "Applied At",
        ]]

        for applicant in applicant_data:
            applicant_rows.append([
                Paragraph(safe_text(applicant["name"]), styles["BodyText"]),
                Paragraph(safe_text(applicant["email"]), styles["BodyText"]),
                Paragraph(safe_text(applicant["phone"]), styles["BodyText"]),
                Paragraph(safe_text(applicant["organization"]), styles["BodyText"]),
                Paragraph(safe_text(applicant["status"]), styles["BodyText"]),
                Paragraph(safe_text(applicant["applied_at"]), styles["BodyText"]),
            ])

        applicants_table = Table(
            applicant_rows,
            colWidths=[27*mm, 37*mm, 23*mm, 30*mm, 20*mm, 35*mm],
            repeatRows=1,
        )
        applicants_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1769E8")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(applicants_table)

    elif applicant_data:
        applicant = applicant_data[0]
        for label, key in [
            ("Name", "name"),
            ("Email", "email"),
            ("Phone", "phone"),
            ("Organization", "organization"),
            ("Application Status", "status"),
            ("Applied At", "applied_at"),
        ]:
            story.append(Paragraph(
                f"<b>{label}:</b> {safe_text(applicant[key])}",
                styles["BodyText"],
            ))
            story.append(Spacer(1, 3 * mm))

    doc.build(story)
    buffer.seek(0)

    filename = f"RESQ_Mission_{mission_id}.pdf"

    return send_file(
        buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=filename,
    )




@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "ngo":
        return redirect(url_for("volunteer"))

    # Actual emergency reports from PostgreSQL.
    reports = store.reports

    # Actual Random Forest prediction results.
    predictions = get_predictions()

    high_risk_count = sum(
        1 for prediction in predictions
        if prediction.get("risk") == "High"
    )

    # Actual resource requests, registered volunteers,
    # and inventory records from PostgreSQL.
    with SessionLocal() as db:
        request_count = db.query(ResourceRequest).count()

        volunteer_count = (
            db.query(User)
            .filter(User.role == "volunteer")
            .count()
        )

        inventory_rows = (
            db.query(InventoryItem)
            .order_by(InventoryItem.item)
            .all()
        )

        resources = [
            {
                "name": item.item,
                "value": item.available,
                "color": "#1769E8",
            }
            for item in inventory_rows
        ]

    return render_template(
        "dashboard.html",
        reports_count=len(reports),
        reports=reports,
        request_count=request_count,
        volunteer_count=volunteer_count,
        high_risk_count=high_risk_count,
        trend=predictions,
        by_state=store.reports_by_state(),
        resources=resources,
        active="dashboard",
        layout="ngo",
    )



@app.route("/resources", methods=["GET", "POST"])
def resources():
    from sqlalchemy import func

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "ngo":
        return redirect(url_for("volunteer"))

    user_id = int(session["user_id"])

    with SessionLocal() as db:
        current_user = db.get(User, user_id)

        if not current_user:
            session.clear()
            return redirect(url_for("login"))

        current_organization = (
            current_user.organization
            or current_user.full_name
            or current_user.email
        )
        organization_key = (current_user.organization or "").strip().lower()
        organization_user_ids = (
            db.query(User.id)
            .filter(
                User.role == "ngo",
                func.lower(func.trim(User.organization)) == organization_key,
            )
            .all()
            if organization_key
            else [(user_id,)]
        )
        organization_user_ids = [row[0] for row in organization_user_ids]

        # Only the first NGO to access the new inventory system
        # will receive existing unassigned inventory records.
        db.query(InventoryItem).filter(
            InventoryItem.user_id.is_(None)
        ).update(
            {InventoryItem.user_id: user_id},
            synchronize_session=False
        )

        # Seed initial inventory if the database is empty.
        if db.query(InventoryItem).count() == 0:
            for row in store.inventory:
                db.add(InventoryItem(
                    user_id=user_id,
                    item=row["item"],
                    available=row["available"],
                    in_use=row["in_use"],
                    reserved=row["reserved"],
                    icon=row.get("icon", "package"),
                ))
            db.flush()

        db.commit()

        if request.method == "POST":
            action = (request.form.get("action") or "").strip()

            # -----------------------------------------
            # ADD INVENTORY
            # -----------------------------------------
            if action == "add":
                item_name = (
                    request.form.get("item") or ""
                ).strip()

                icon = (
                    request.form.get("icon") or "package"
                ).strip()

                try:
                    available = int(request.form.get("available", 0))
                    in_use = int(request.form.get("in_use", 0))
                    reserved = int(request.form.get("reserved", 0))
                except (TypeError, ValueError):
                    flash("Please enter valid stock quantities.")
                    return redirect(url_for("resources"))

                if not item_name:
                    flash("Stock name is required.")

                elif min(available, in_use, reserved) < 0:
                    flash("Stock quantities cannot be negative.")

                else:
                    existing = db.query(InventoryItem).filter(
                        InventoryItem.user_id.in_(organization_user_ids),
                        func.lower(InventoryItem.item) == item_name.lower()
                    ).first()

                    if existing:
                        flash("This stock already exists in your inventory.")
                    else:
                        db.add(InventoryItem(
                            user_id=user_id,
                            item=item_name,
                            available=available,
                            in_use=in_use,
                            reserved=reserved,
                            icon=icon,
                        ))
                        db.commit()
                        flash("Stock added to your organization's inventory.")

                return redirect(url_for("resources"))

            # -----------------------------------------
            # UPDATE INVENTORY
            # -----------------------------------------
            elif action == "update":
                try:
                    item_id = int(request.form.get("item_id", 0))
                    available = int(request.form.get("available", 0))
                    in_use = int(request.form.get("in_use", 0))
                    reserved = int(request.form.get("reserved", 0))
                except (TypeError, ValueError):
                    flash("Please enter valid inventory details.")
                    return redirect(url_for("resources"))

                if min(available, in_use, reserved) < 0:
                    flash("Stock quantities cannot be negative.")
                    return redirect(url_for("resources"))

                inventory_item = db.query(InventoryItem).filter_by(
                    id=item_id,
                ).filter(
                    InventoryItem.user_id.in_(organization_user_ids)
                ).first()

                if not inventory_item:
                    flash("Inventory item not found or access denied.")
                else:
                    inventory_item.available = available
                    inventory_item.in_use = in_use
                    inventory_item.reserved = reserved

                    db.commit()
                    flash("Inventory updated successfully.")

                return redirect(url_for("resources"))

            # -----------------------------------------
            # DELETE INVENTORY
            # -----------------------------------------
            elif action == "delete":
                try:
                    item_id = int(request.form.get("item_id", 0))
                except (TypeError, ValueError):
                    flash("Invalid inventory item.")
                    return redirect(url_for("resources"))

                inventory_item = db.query(InventoryItem).filter_by(
                    id=item_id,
                ).filter(
                    InventoryItem.user_id.in_(organization_user_ids)
                ).first()

                if not inventory_item:
                    flash("Inventory item not found or access denied.")
                else:
                    db.delete(inventory_item)
                    db.commit()
                    flash("Inventory item deleted.")

                return redirect(url_for("resources"))

            # -----------------------------------------
            # SUBMIT RESOURCE REQUEST
            # -----------------------------------------
            elif action == "request":
                item_name = (
                    request.form.get("item") or ""
                ).strip()

                notes = (
                    request.form.get("notes") or ""
                ).strip()

                try:
                    quantity = int(request.form.get("quantity", 0))
                except (TypeError, ValueError):
                    quantity = 0

                if not item_name:
                    flash("Please select a stock.")

                elif quantity < 1:
                    flash("Quantity must be at least 1.")

                else:
                    # Requests can only target stock owned by this organization.
                    resource_exists = db.query(InventoryItem.id).filter(
                        InventoryItem.user_id.in_(organization_user_ids),
                        func.lower(InventoryItem.item) == item_name.lower()
                    ).first()

                    if not resource_exists:
                        flash(
                            "Selected stock is not available in your "
                            "organization's inventory."
                        )
                    else:
                        new_request = ResourceRequest(
                            requester_id=user_id,
                            item=item_name,
                            quantity=quantity,
                            notes=notes,
                            status="Pending",
                        )

                        db.add(new_request)

                        requester = db.get(User, user_id)

                        # Notify Admin and NGO accounts
                        recipient_ids = get_admin_ngo_ids(db)

                        create_user_notifications(
                            db=db,
                            recipient_ids=recipient_ids,
                            kind="resource",
                            title="New Stock Request",
                            location=(
                                requester.organization
                                if requester and requester.organization
                                else "RESQ"
                            ),
                            description=(
                                f"{requester.organization if requester else 'An organization'} "
                                f"requested {quantity} unit(s) of {item_name}. "
                                f"Notes: {notes or 'No additional notes'}."
                            ),
                        )

                        db.commit()

                        flash("Stock request submitted successfully.")
                        

                return redirect(url_for("resources"))

            # -----------------------------------------
            # APPROVE RESOURCE REQUEST
            # -----------------------------------------
            elif action == "approve_request":
                try:
                    request_id = int(
                        request.form.get("request_id", 0)
                    )
                except (TypeError, ValueError):
                    request_id = 0

                resource_request = (
                    db.query(ResourceRequest)
                    .filter_by(id=request_id)
                    .with_for_update()
                    .first()
                )

                if not resource_request:
                    flash("Stock request not found.")

                elif resource_request.status != "Pending":
                    flash("This request has already been reviewed.")

                elif resource_request.requester_id not in organization_user_ids:
                    flash(
                        "Your organization can only approve its own stock requests."
                    )

                else:
                    supplier_stocks = (
                        db.query(InventoryItem)
                        .filter(
                            InventoryItem.user_id.in_(organization_user_ids),
                            func.lower(InventoryItem.item)
                            == resource_request.item.lower()
                        )
                        .order_by(InventoryItem.id.asc())
                        .with_for_update()
                        .all()
                    )
                    available_total = sum(
                        stock.available for stock in supplier_stocks
                    )

                    if not supplier_stocks:
                        flash(
                            "Your organization does not have this stock."
                        )

                    elif available_total < resource_request.quantity:
                        flash(
                            "Insufficient available stock in your organization."
                        )

                    else:
                        remaining = resource_request.quantity
                        for supplier_stock in supplier_stocks:
                            reserved = min(supplier_stock.available, remaining)
                            supplier_stock.available -= reserved
                            supplier_stock.reserved += reserved
                            remaining -= reserved
                            if remaining == 0:
                                break

                        resource_request.supplier_id = user_id
                        resource_request.reviewed_by = user_id
                        resource_request.status = "Approved"

                        if resource_request.requester_id:
                            db.add(Notification(
                                user_id=resource_request.requester_id,
                                kind="resource",
                                title="Stock Request Approved",
                                location=current_organization,
                                description=(
                                    f"Your request for "
                                    f"{resource_request.quantity} "
                                    f"{resource_request.item} has been approved "
                                    f"by {current_organization}. "
                                    f"The stocks have been reserved."
                                ),
                                unread=True,
                            ))

                        db.commit()
                        flash("Request approved and stock reserved successfully.")

                return redirect(url_for("resources"))

            # -----------------------------------------
            # REJECT RESOURCE REQUEST
            # -----------------------------------------
            elif action == "reject_request":
                try:
                    request_id = int(
                        request.form.get("request_id", 0)
                    )
                except (TypeError, ValueError):
                    request_id = 0

                resource_request = (
                    db.query(ResourceRequest)
                    .filter_by(id=request_id)
                    .with_for_update()
                    .first()
                )

                if not resource_request:
                    flash("Stock request not found.")

                elif resource_request.status != "Pending":
                    flash("This request has already been reviewed.")

                elif resource_request.requester_id not in organization_user_ids:
                    flash(
                        "Your organization can only reject its own stock requests."
                    )

                else:
                    supplier_stock = (
                        db.query(InventoryItem)
                        .filter(
                            InventoryItem.user_id.in_(organization_user_ids),
                            func.lower(InventoryItem.item)
                            == resource_request.item.lower()
                        )
                        .first()
                    )

                    if not supplier_stock:
                        flash(
                            "Only an NGO that has this stock in its inventory "
                            "can reject the request."
                        )
                        return redirect(url_for("resources"))

                    resource_request.status = "Rejected"
                    resource_request.reviewed_by = user_id
                    resource_request.supplier_id = user_id

                    if resource_request.requester_id:
                        db.add(Notification(
                            user_id=resource_request.requester_id,
                            kind="resource",
                            title="Stock Request Rejected",
                            location=current_organization,
                            description=(
                                f"Your request for "
                                f"{resource_request.quantity} "
                                f"{resource_request.item} was rejected by "
                                f"{current_organization}."
                            ),
                            unread=True,
                        ))

                    db.commit()
                    flash("Stock request rejected.")

                return redirect(url_for("resources"))

        # -----------------------------------------
        # INDIVIDUAL NGO INVENTORY
        # -----------------------------------------
        inventory = (
            db.query(InventoryItem)
            .filter(InventoryItem.user_id.in_(organization_user_ids))
            .order_by(InventoryItem.item.asc())
            .all()
        )

        # -----------------------------------------
        # COMBINED STOCK FROM ALL NGOS
        # -----------------------------------------
        totals = db.query(
            func.coalesce(func.sum(InventoryItem.available), 0),
            func.coalesce(func.sum(InventoryItem.in_use), 0),
            func.coalesce(func.sum(InventoryItem.reserved), 0),
        ).one()

        total_available = int(totals[0])
        total_in_use = int(totals[1])
        total_reserved = int(totals[2])

        # -----------------------------------------
        # RESOURCE OPTIONS FROM ALL NGOS
        # -----------------------------------------
        resource_options = [
            row[0]
            for row in (
                db.query(InventoryItem.item)
                .distinct()
                .order_by(InventoryItem.item.asc())
                .all()
            )
        ]

        # -----------------------------------------
        # RECENT REQUESTS FROM ALL NGOS
        # -----------------------------------------
        recent_records = (
            db.query(ResourceRequest, User)
            .outerjoin(
                User,
                ResourceRequest.requester_id == User.id
            )
            .order_by(ResourceRequest.created_at.desc())
            .limit(50)
            .all()
        )

        recent_requests = []

        for resource_request, requester in recent_records:
            supplier = (
                db.get(User, resource_request.supplier_id)
                if resource_request.supplier_id
                else None
            )
            requester_organization_key = (
                (requester.organization or "").strip().lower()
                if requester
                else ""
            )
            same_organization_request = (
                resource_request.requester_id in organization_user_ids
                or (
                    requester is not None
                    and bool(organization_key)
                    and requester_organization_key == organization_key
                )
            )
            can_respond = (
                db.query(InventoryItem.id)
                .filter(
                    InventoryItem.user_id.in_(organization_user_ids),
                    func.lower(InventoryItem.item)
                    == resource_request.item.lower()
                )
                .first()
                is not None
            )

            recent_requests.append({
                "id": resource_request.id,
                "item": resource_request.item,
                "quantity": resource_request.quantity,
                "notes": resource_request.notes,
                "status": resource_request.status,
                "created_at": resource_request.created_at,
                "requester_id": resource_request.requester_id,
                "requester_name": (
                    requester.organization or requester.full_name
                    if requester else "Legacy request"
                ),
                "supplier_name": (
                    supplier.organization or supplier.full_name
                    if supplier else "-"
                ),
                "is_own_request": same_organization_request,
                "can_respond": can_respond and same_organization_request,
            })

    return render_template(
        "resources.html",
        inventory=inventory,
        requests=recent_requests,
        resource_options=resource_options,
        total_available=total_available,
        total_in_use=total_in_use,
        total_reserved=total_reserved,
        current_organization=current_organization,
        active="resources",
        layout="ngo",
    )



@app.route("/notifications")
def notifications():
    user_id = session.get("user_id")

    if not user_id:
        flash("Please log in to view your notifications.")
        return redirect(url_for("login"))

    selected_id = request.args.get("id", type=int)

    with SessionLocal() as db:
        user = db.get(User, user_id)

        if not user:
            session.clear()
            flash("Please log in again.")
            return redirect(url_for("login"))

        db_notifications = (
            db.query(Notification)
            .filter_by(user_id=user.id)
            .order_by(Notification.created_at.desc())
            .all()
        )

        notifications = []

        for item in db_notifications:
            notifications.append({
                "id": item.id,
                "title": item.title,
                "kind": item.kind,
                "location": item.location or "RESQ",
                "meta": item.location or "Mission application update",
                "description": item.description or "",
                "date": format_malaysia(item.created_at, "%d %B %Y"),
                "time": format_malaysia(item.created_at, "%I:%M %p"),
                "datetime_label": format_malaysia(
                    item.created_at,
                    "%d %B %Y, %I:%M %p",
                ),
                "unread": item.unread,
            })

        selected = next(
            (
                item for item in notifications
                if item["id"] == selected_id
            ),
            notifications[0] if notifications else None,
        )

        if selected:
            selected_record = db.get(Notification, selected["id"])
            if selected_record and selected_record.unread:
                selected_record.unread = False
                selected["unread"] = False
                db.commit()

    return render_template(
        "notifications.html",
        notifications=notifications,
        selected=selected,
        active="messages",
        layout=session.get("role", "volunteer"),
    )


@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))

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
                    "address": request.form.get("address", "").strip() or store.profile.get("address", ""),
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
    return render_template(
    "profile.html",
    error=error,
    active="settings",
    layout=session.get("role", "volunteer"),
)


@app.route("/about")
def about():
    return render_template("about.html", current="about")



@app.route("/api/predictions")
def api_predictions():
    selected_date = request.args.get(
        "date", "2027-01-01"
    )

    try:
        predictions = get_predictions(selected_date)
    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid date. Select a date in 2027."
        }), 400

    return jsonify({
        "predictions": predictions,
        "places": PLACES,
        "center": MALAYSIA_CENTER,
        "selected_date": selected_date,
        "forecast_type": (
            "Historical monthly baseline scenario (2020-2025)"
        ),
    })



if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)



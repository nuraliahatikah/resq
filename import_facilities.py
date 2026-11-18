import csv
import io
import requests
from datetime import datetime
from database import SessionLocal
from models import Facility

SOURCE_URL = (
    "https://raw.githubusercontent.com/"
    "MoH-Malaysia/data-resources-public/"
    "main/facilities_master.csv"
)

print("Downloading Malaysia healthcare facilities...")

response = requests.get(SOURCE_URL, timeout=60)
response.raise_for_status()

reader = csv.DictReader(
    io.StringIO(response.content.decode("utf-8-sig"))
)

selected = [
    row for row in reader
    if row.get("KATEGORI_FASILITI", "").strip().upper()
    in {"HOSPITAL", "KLINIK"}
]

imported = 0
updated = 0
skipped = 0

with SessionLocal() as db:
    for row in selected:
        code = (row.get("KOD_FASILITI") or "").strip()
        name = (row.get("NAMA") or "").strip()

        if not code or not name:
            skipped += 1
            continue

        try:
            latitude = float(row["LATITUD"])
            longitude = float(row["LONGITUD"])
        except (ValueError, TypeError):
            skipped += 1
            continue

        if not (-90 <= latitude <= 90 and
                -180 <= longitude <= 180):
            skipped += 1
            continue

        category = row["KATEGORI_FASILITI"].strip().upper()

        facility_type = (
            "hospital" if category == "HOSPITAL"
            else "clinic"
        )

        address_parts = [
            row.get("ALAMAT", ""),
            row.get("BANDAR", ""),
            row.get("POSKOD", "")
        ]

        address = ", ".join(
            part.strip()
            for part in address_parts
            if part and part.strip()
        )

        facility = (
            db.query(Facility)
            .filter_by(external_id=code)
            .first()
        )

        if facility is None:
            facility = Facility(
                external_id=code,
                name=name,
                facility_type=facility_type,
                state=(row.get("NEGERI") or "").strip(),
                district=(row.get("DAERAH") or "").strip(),
                address=address,
                phone=(row.get("TELEFON") or "").strip(),
                latitude=latitude,
                longitude=longitude,
                status=(
                    "Active"
                    if (row.get("STATUS") or "").strip().upper() == "BUKA"
                    else (row.get("STATUS") or "").strip()
                ),
                source="MOH Malaysia",
                source_url=SOURCE_URL,
                last_verified_at=datetime.utcnow()
            )
            db.add(facility)
            imported += 1

        else:
            facility.name = name
            facility.facility_type = facility_type
            facility.state = (row.get("NEGERI") or "").strip()
            facility.district = (row.get("DAERAH") or "").strip()
            facility.address = address
            facility.phone = (row.get("TELEFON") or "").strip()
            facility.latitude = latitude
            facility.longitude = longitude
            facility.source = "MOH Malaysia"
            facility.source_url = SOURCE_URL
            facility.last_verified_at = datetime.utcnow()

            updated += 1

    db.commit()

    print("\n=== FACILITY IMPORT RESULTS ===")
    print("New records:", imported)
    print("Updated records:", updated)
    print("Skipped records:", skipped)

    print("\n=== DATABASE TOTALS ===")

    for facility_type in ["hospital", "clinic"]:
        count = (
            db.query(Facility)
            .filter_by(facility_type=facility_type)
            .count()
        )
        print(f"{facility_type.title()}: {count}")

    print("Total:", db.query(Facility).count())

print("\nHealthcare facility import completed.")

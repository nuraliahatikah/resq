from __future__ import annotations

from io import BytesIO
import mimetypes
import os
from pathlib import Path

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from flask import abort, send_file, send_from_directory
from werkzeug.datastructures import FileStorage

load_dotenv()

BUCKET_NAME = "uploads"
_UPLOAD_FOLDER = Path(__file__).resolve().parent.parent / "uploads" / "reports"
_UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

_STORAGE_ENV = {
    "AWS_ACCESS_KEY_ID": os.getenv("AWS_ACCESS_KEY_ID"),
    "AWS_SECRET_ACCESS_KEY": os.getenv("AWS_SECRET_ACCESS_KEY"),
    "AWS_ENDPOINT_URL_S3": os.getenv("AWS_ENDPOINT_URL_S3"),
    "AWS_REGION": os.getenv("AWS_REGION"),
}

if any(_STORAGE_ENV.values()):
    missing = [name for name, value in _STORAGE_ENV.items() if not value]
    if missing:
        raise RuntimeError(
            "Neon Object Storage is partially configured; missing "
            + ", ".join(missing)
        )

    _s3 = boto3.client(
        "s3",
        endpoint_url=_STORAGE_ENV["AWS_ENDPOINT_URL_S3"],
        aws_access_key_id=_STORAGE_ENV["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=_STORAGE_ENV["AWS_SECRET_ACCESS_KEY"],
        region_name=_STORAGE_ENV["AWS_REGION"],
        config=Config(
            signature_version="s3v4",
            s3={"addressing_style": "path"},
        ),
    )
else:
    _s3 = None


def save_report_upload(upload: FileStorage, filename: str) -> str:
    if _s3 is None:
        upload.save(_UPLOAD_FOLDER / filename)
        return filename

    key = f"reports/{filename}"
    upload.stream.seek(0)
    _s3.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=upload.stream,
        ContentType=upload.mimetype or "application/octet-stream",
    )
    return key


def read_report_upload(
    key: str,
    upload_folder: str,
) -> tuple[bytes, str | None] | None:
    filename = Path(key).name
    if _s3 is None:
        local_file = Path(upload_folder) / filename
        if not local_file.is_file():
            return None
        return local_file.read_bytes(), mimetypes.guess_type(filename)[0]

    try:
        stored_object = _s3.get_object(
            Bucket=BUCKET_NAME,
            Key=f"reports/{filename}",
        )
    except ClientError as error:
        error_code = error.response.get("Error", {}).get("Code")
        if error_code not in {"NoSuchKey", "404", "NotFound"}:
            raise

        legacy_file = Path(upload_folder) / filename
        if legacy_file.is_file():
            return legacy_file.read_bytes(), mimetypes.guess_type(filename)[0]
        return None

    body = stored_object["Body"]
    try:
        content = body.read()
    finally:
        body.close()
    return content, stored_object.get("ContentType")


def send_report_upload(
    key: str,
    upload_folder: str,
    *,
    as_attachment: bool = False,
):
    filename = Path(key).name
    stored_file = read_report_upload(key, upload_folder)
    if stored_file is None:
        abort(404)

    content, content_type = stored_file
    return send_file(
        BytesIO(content),
        mimetype=content_type,
        download_name=filename,
        as_attachment=as_attachment,
    )

"""
SetPoint — Google Drive + PDF Rendering
Mimir Logic LLC

Pulls blueprint / progression PDFs from Drive and renders the requested page
to an image. This is the piece that AI Studio could NOT do: it needs a real
server runtime holding a service-account credential, plus the poppler binary
(installed via the Dockerfile) for rendering.

Credential handling:
  - GOOGLE_SERVICE_ACCOUNT_JSON holds the service-account JSON as a string.
  - On Cloud Run, store it in Secret Manager and mount it as that env var.
  - NEVER commit the JSON to the repo. .gitignore must exclude it.

Error handling: exceptions are logged in full, but the UI only ever sees a
short generic message — provider/credential details never reach the floor.
"""

from __future__ import annotations

import os
import io
import json
import logging

import streamlit as st
from PIL import Image
from pdf2image import convert_from_bytes
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

logger = logging.getLogger("setpoint.drive")

_SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


@st.cache_resource
def get_drive_service():
    """Build a read-only Drive service from the service-account credential."""
    creds_json = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON")
    if not creds_json:
        logger.info("GOOGLE_SERVICE_ACCOUNT_JSON not set; Drive disabled")
        return None
    try:
        creds_dict = json.loads(creds_json)
        creds = service_account.Credentials.from_service_account_info(
            creds_dict, scopes=_SCOPES
        )
        return build("drive", "v3", credentials=creds)
    except Exception:
        logger.exception("Drive service init failed")
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def load_pdf_from_drive(file_id: str) -> bytes | None:
    """Download a PDF from Drive by file ID. Returns raw bytes or None."""
    if not file_id:
        return None
    service = get_drive_service()
    if not service:
        return None
    try:
        request = service.files().get_media(fileId=file_id)
        buf = io.BytesIO()
        downloader = MediaIoBaseDownload(buf, request)
        done = False
        while not done:
            _, done = downloader.next_chunk()
        return buf.getvalue()
    except Exception:
        logger.exception("Drive download failed for file_id=%s", file_id)
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def pdf_bytes_to_image(pdf_bytes: bytes, page: int = 1) -> Image.Image | None:
    """Render one page of a PDF to a PIL image. Requires poppler (Dockerfile)."""
    if not pdf_bytes:
        return None
    try:
        images = convert_from_bytes(
            pdf_bytes, dpi=150, first_page=page, last_page=page
        )
        return images[0] if images else None
    except Exception:
        logger.exception("PDF render failed (is poppler installed?)")
        return None


def render_drive_pdf(file_id: str, caption: str, page: int = 1) -> None:
    """
    UI helper: download + render a Drive PDF into the page, with consistent,
    non-leaky fallbacks for every failure mode (missing id, download fail,
    render fail). Used for BOTH blueprint and progression so they behave the same.
    """
    if not file_id:
        st.info(f"📂 {caption} — add the Drive file ID to FAMILY_MAP to display it here.")
        return

    pdf_bytes = load_pdf_from_drive(file_id)
    if not pdf_bytes:
        st.warning(f"{caption}: could not load from Drive. Notify maintenance.")
        return

    img = pdf_bytes_to_image(pdf_bytes, page=page)
    if not img:
        st.warning(f"{caption}: loaded but could not render. Check poppler install.")
        return

    st.image(img, use_container_width=True, caption=caption)

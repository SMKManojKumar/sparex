"""Vercel entrypoint for the SpareX Nova Flask app."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# Vercel serverless filesystem is read-only except /tmp.
os.environ.setdefault("SPAREX_UPLOAD_DIR", "/tmp/sparex_uploads")
os.environ.setdefault("SPAREX_DB_PATH", "/tmp/sprex.db")

from app import app  # noqa: E402

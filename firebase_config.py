"""Optional Firebase access for features that use Firestore."""

from pathlib import Path

import firebase_admin
from firebase_admin import credentials, firestore


_CREDENTIALS_FILE = Path(__file__).resolve().parent / "firebase.json"


def get_db():
    """Return a Firestore client when credentials are configured, else None."""
    if not _CREDENTIALS_FILE.is_file():
        return None

    try:
        app = firebase_admin.get_app()
    except ValueError:
        app = firebase_admin.initialize_app(
            credentials.Certificate(str(_CREDENTIALS_FILE))
        )
    return firestore.client(app=app)

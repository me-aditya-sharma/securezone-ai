"""
Owner: Aditya. Day 4 deliverable.

Fill this in with real Firebase Admin SDK calls once the service account JSON
is set up (see backend/.env.example -> FIREBASE_CREDENTIALS_PATH).
Never commit the real service account file — it's in .gitignore already.

Reference: https://firebase.google.com/docs/cloud-messaging/send-message
"""
import firebase_admin
from firebase_admin import credentials, messaging

from app.core.config import settings

_firebase_app = None


def _get_firebase_app():
    global _firebase_app
    if _firebase_app is None:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
        _firebase_app = firebase_admin.initialize_app(cred)
    return _firebase_app


def send_guardian_push(guardian_id: int, transaction_id: int) -> bool:
    """
    TODO (Aditya, Day 4): look up the guardian's fcm_token from the DB,
    build the message payload, and send it. Keep the payload field names
    in sync with docs/API_CONTRACT.md so the Flutter guardian screen can
    parse it without guessing.
    """
    # Placeholder implementation — replace before Day 4 checkpoint.
    print(f"[FCM STUB] Would send guardian push: guardian_id={guardian_id}, transaction_id={transaction_id}")
    return True

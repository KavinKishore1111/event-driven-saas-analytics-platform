import uuid
from datetime import datetime, timezone


def base_event(event_type, user_id, event_time, session_id=None):
    return {
        "event_id": str(uuid.uuid4()),
        "event_type": event_type,
        "event_version": 1,
        "event_timestamp": event_time.isoformat(),
        "producer": "user_simulation_service",
        "user_id": str(user_id),
        "session_id": str(session_id) if session_id else None,
        "device_type": None,
        "country": None,
        "event_properties": {}
    }
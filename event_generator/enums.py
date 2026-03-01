from enum import Enum

class EventType(str, Enum):
    USER_SIGNUP = "user_signup"
    LOGIN = "login"
    SESSION_START = "session_start"
    SESSION_END = "session_end"
    FEATURE_USED = "feature_used"
    SUBSCRIPTION_STARTED = "subscription_started"
    SUBSCRIPTION_CANCELLED = "subscription_cancelled"
    PAYMENT_SUCCESS = "payment_success"
    PAYMENT_FAILED = "payment_failed"
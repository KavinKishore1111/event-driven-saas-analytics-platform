import random

DEVICE_TYPES = ["android", "ios", "web"]
COUNTRIES = ["India", "US", "UK", "Germany", "Canada"]

PLANS = {
    "free": {"price": 0, "billing_cycle": None},
    "premium_monthly": {"price": 299, "billing_cycle": "monthly"},
    "premium_yearly": {"price": 2999, "billing_cycle": "yearly"},
}

FEATURES = [
    {"name": "playlist_create", "category": "core"},
    {"name": "playlist_share", "category": "social"},
    {"name": "download_song", "category": "premium"},
    {"name": "skip_unlimited", "category": "premium"},
]

ACQUISITION_CHANNELS = ["google_ads", "facebook_ads", "organic", "referral"]

CHURN_PROBABILITY = 0.003 
UPGRADE_PROBABILITY = 0.025
DAILY_ACTIVE_PROBABILITY = 0.6
PAYMENT_FAILURE_PROBABILITY = 0.04
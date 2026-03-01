import uuid
import random
from datetime import timedelta
from event_generator.config import *
from event_generator.enums import EventType
from event_generator.models import base_event
from event_generator.revenue_engine import choose_paid_plan, simulate_payment


class User:
    def __init__(self):
        self.user_id = uuid.uuid4()
        self.plan = "free"
        self.active = True
        self.country = random.choice(COUNTRIES)
        self.device = random.choice(DEVICE_TYPES)

        self.subscription_start_date = None
        self.last_payment_date = None

    # -------------------------
    # Signup
    # -------------------------
    def signup_event(self, simulation_date):
        event_time = simulation_date + timedelta(seconds=random.randint(0, 86400))
        event = base_event(EventType.USER_SIGNUP.value, self.user_id, event_time)

        event["device_type"] = self.device
        event["country"] = self.country
        event["event_properties"] = {
            "acquisition_channel": random.choice(ACQUISITION_CHANNELS),
            "plan_selected": "free"
        }
        return event

    # -------------------------
    # Daily Activity
    # -------------------------
    def simulate_daily_activity(self, simulation_date):
        events = []

        if not self.active:
            return events

        if random.random() > DAILY_ACTIVE_PROBABILITY:
            return events

        session_id = uuid.uuid4()
        session_time = simulation_date + timedelta(seconds=random.randint(0, 86400))

        # Session start
        session_start = base_event(
            EventType.SESSION_START.value, self.user_id, session_time, session_id
        )
        session_start["device_type"] = self.device
        session_start["country"] = self.country
        events.append(session_start)

        # Feature usage
        for _ in range(random.randint(1, 5)):
            feature = random.choice(FEATURES)
            feature_time = session_time + timedelta(seconds=random.randint(10, 600))

            feature_event = base_event(
                EventType.FEATURE_USED.value, self.user_id, feature_time, session_id
            )
            feature_event["device_type"] = self.device
            feature_event["country"] = self.country
            feature_event["event_properties"] = {
                "feature_name": feature["name"],
                "feature_category": feature["category"]
            }
            events.append(feature_event)

        # Session end
        session_end_time = session_time + timedelta(seconds=random.randint(600, 3600))
        session_end = base_event(
            EventType.SESSION_END.value, self.user_id, session_end_time, session_id
        )
        session_end["device_type"] = self.device
        session_end["country"] = self.country
        session_end["event_properties"] = {
            "session_duration_seconds": random.randint(60, 1800)
        }
        events.append(session_end)

        return events

    # -------------------------
    # Upgrade
    # -------------------------
    def maybe_upgrade(self, simulation_date):
        if self.plan == "free" and random.random() < UPGRADE_PROBABILITY:

            plan = choose_paid_plan()
            success, payment_data = simulate_payment(plan)

            event_time = simulation_date + timedelta(seconds=random.randint(0, 86400))

            if success:
                self.plan = plan
                self.subscription_start_date = simulation_date
                self.last_payment_date = simulation_date

                subscription_event = base_event(
                    EventType.SUBSCRIPTION_STARTED.value,
                    self.user_id,
                    event_time
                )

                subscription_event["event_properties"] = {
                    "plan_type": plan,
                    "price": PLANS[plan]["price"],
                    "billing_cycle": PLANS[plan]["billing_cycle"],
                    "payment_method": "UPI"
                }

                payment_event = base_event(
                    EventType.PAYMENT_SUCCESS.value,
                    self.user_id,
                    event_time
                )
                payment_event["event_properties"] = payment_data

                return [subscription_event, payment_event]

            else:
                payment_event = base_event(
                    EventType.PAYMENT_FAILED.value,
                    self.user_id,
                    event_time
                )
                payment_event["event_properties"] = payment_data
                return [payment_event]

        return []

    # -------------------------
    # Recurring Payment
    # -------------------------
    def maybe_recurring_payment(self, simulation_date):
        if self.plan != "free" and self.last_payment_date:

            billing_cycle_days = 30 if self.plan == "premium_monthly" else 365

            if (simulation_date - self.last_payment_date).days >= billing_cycle_days:
                self.last_payment_date = simulation_date

                event_time = simulation_date + timedelta(seconds=random.randint(0, 86400))

                payment_event = base_event(
                    EventType.PAYMENT_SUCCESS.value,
                    self.user_id,
                    event_time
                )

                payment_event["event_properties"] = {
                    "amount": PLANS[self.plan]["price"],
                    "currency": "INR",
                    "plan_type": self.plan
                }

                return [payment_event]

        return []

    # -------------------------
    # Churn
    # -------------------------
    def maybe_churn(self, simulation_date):

        if self.plan == "free":
            return []

        # Require at least 30 days before churn allowed
        if not self.subscription_start_date:
            return []

        days_active = (simulation_date - self.subscription_start_date).days

        if days_active < 30:
            return []

        # Realistic daily churn probability
        if random.random() < CHURN_PROBABILITY:

            self.plan = "free"
            self.active = False

            event_time = simulation_date + timedelta(seconds=random.randint(0, 86400))

            churn_event = base_event(
                EventType.SUBSCRIPTION_CANCELLED.value,
                self.user_id,
                event_time
            )

            churn_event["event_properties"] = {
                "cancel_reason": random.choice(["too_expensive", "low_usage"]),
                "was_trial": False
            }

            return [churn_event]

        return []
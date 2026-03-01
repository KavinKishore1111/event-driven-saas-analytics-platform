import random
from event_generator.config import PLANS, PAYMENT_FAILURE_PROBABILITY


def choose_paid_plan():
    return random.choice(["premium_monthly", "premium_yearly"])


def simulate_payment(plan_name):
    plan = PLANS[plan_name]
    success = random.random() > PAYMENT_FAILURE_PROBABILITY

    return success, {
        "amount": plan["price"],
        "currency": "INR",
        "plan_type": plan_name
    }
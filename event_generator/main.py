import random
from datetime import datetime, timedelta
from event_generator.behavior_engine import User
from event_generator.postgres_writer import PostgresWriter


SIMULATION_START = datetime(2025, 1, 1)
SIMULATION_DAYS = 180


def run_simulation():

    writer = PostgresWriter()
    users = []

    total_events = 0

    for day_offset in range(SIMULATION_DAYS):

        simulation_date = SIMULATION_START + timedelta(days=day_offset)

        print(f"Simulating {simulation_date.date()}")

        # -------------------------
        # Daily user acquisition
        # -------------------------
        daily_new_users = random.randint(10, 30)

        for _ in range(daily_new_users):
            user = User()
            users.append(user)

            signup_event = user.signup_event(simulation_date)
            writer.insert_event(signup_event)
            total_events += 1

        # -------------------------
        # Existing user behavior
        # -------------------------
        for user in users:

            events = []
            events.extend(user.simulate_daily_activity(simulation_date))
            events.extend(user.maybe_upgrade(simulation_date))
            events.extend(user.maybe_recurring_payment(simulation_date))
            events.extend(user.maybe_churn(simulation_date))

            for event in events:
                writer.insert_event(event)
                total_events += 1

    writer.close()
    print(f"Total events generated: {total_events}")


if __name__ == "__main__":
    run_simulation()
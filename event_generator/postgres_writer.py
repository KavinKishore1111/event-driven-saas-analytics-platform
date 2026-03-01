import os
import json
import psycopg2
from psycopg2.extras import Json
from dotenv import load_dotenv


class PostgresWriter:
    def __init__(self):
        load_dotenv()

        self.connection = psycopg2.connect(
            host=os.getenv("POSTGRES_HOST"),
            port=os.getenv("POSTGRES_PORT"),
            dbname=os.getenv("POSTGRES_DB"),
            user=os.getenv("POSTGRES_USER"),
            password=os.getenv("POSTGRES_PASSWORD"),
        )

        self.connection.autocommit = True
        self.cursor = self.connection.cursor()

    def insert_event(self, event: dict):
        query = """
        INSERT INTO raw_user_events (
            event_id,
            user_id,
            event_type,
            event_timestamp,
            session_id,
            device_type,
            country,
            event_version,
            event_properties
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        self.cursor.execute(
            query,
            (
                event["event_id"],
                event["user_id"],
                event["event_type"],
                event["event_timestamp"],
                event.get("session_id"),
                event.get("device_type"),
                event.get("country"),
                event.get("event_version", 1),
                Json(event["event_properties"]),
            ),
        )

    def close(self):
        self.cursor.close()
        self.connection.close()
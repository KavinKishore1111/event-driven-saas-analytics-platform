-- Enable UUID generation (run once per database)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Raw immutable event table (Bronze Layer)
CREATE TABLE raw_user_events (
    event_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL,
    event_type TEXT NOT NULL,
    event_timestamp TIMESTAMP NOT NULL,
    ingestion_timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    session_id UUID,
    device_type TEXT,
    country TEXT,
    event_version INT DEFAULT 1,
    event_properties JSONB NOT NULL
);
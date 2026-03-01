-- Indexes for performance
CREATE INDEX idx_raw_user_events_event_timestamp
    ON raw_user_events(event_timestamp);

CREATE INDEX idx_raw_user_events_user_id
    ON raw_user_events(user_id);

CREATE INDEX idx_raw_user_events_event_type
    ON raw_user_events(event_type);

-- Optional: GIN index for querying JSON fields efficiently
CREATE INDEX idx_raw_user_events_event_properties
    ON raw_user_events
    USING GIN (event_properties);
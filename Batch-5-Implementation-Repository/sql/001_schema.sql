CREATE SCHEMA IF NOT EXISTS analytics;
CREATE TABLE IF NOT EXISTS analytics.events (
 event_id text PRIMARY KEY, entity_id bigint NOT NULL, event_type text NOT NULL,
 amount numeric(18,2), event_time timestamptz NOT NULL, ingested_at timestamptz DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_events_time ON analytics.events(event_time);

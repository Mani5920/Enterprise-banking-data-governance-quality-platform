select event_id, entity_id, event_type, amount, event_time from {{ source('analytics','events') }}

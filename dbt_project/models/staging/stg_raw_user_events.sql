with source as (

    select *
    from {{ source('raw', 'raw_user_events') }}

),

cleaned as (

    select
        event_id,
        user_id,
        event_type,
        event_timestamp,
        ingestion_timestamp,
        session_id,
        device_type,
        country,
        event_version,

        event_properties,

        -- Flatten common JSON fields
        event_properties ->> 'plan_type' as plan_type,
        (event_properties ->> 'amount')::numeric as amount,
        event_properties ->> 'feature_name' as feature_name,
        event_properties ->> 'feature_category' as feature_category,
        event_properties ->> 'billing_cycle' as billing_cycle,
        event_properties ->> 'acquisition_channel' as acquisition_channel

    from source

)

select * from cleaned
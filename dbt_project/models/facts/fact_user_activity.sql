with base as (

    select
        user_id,
        date(event_timestamp) as activity_date,
        event_type,
        session_id,
        (event_properties ->> 'session_duration_seconds')::int as session_duration

    from {{ ref('stg_raw_user_events') }}

),

aggregated as (

    select
        user_id,
        activity_date,

        count(distinct case 
            when event_type = 'session_start' then session_id
        end) as session_count,

        count(case 
            when event_type = 'feature_used' then 1
        end) as feature_usage_count,

        sum(case 
            when event_type = 'session_end' then session_duration
            else 0
        end) as total_session_duration,

        case 
            when count(*) > 0 then true
            else false
        end as is_active

    from base
    where event_type in ('session_start', 'feature_used', 'session_end')
    group by user_id, activity_date

),

joined as (

    select
        a.user_id,
        a.activity_date,
        d.date_day,
        a.session_count,
        a.feature_usage_count,
        a.total_session_duration,
        a.is_active

    from aggregated a
    left join {{ ref('dim_date') }} d
        on a.activity_date = d.date_day

)

select * from joined
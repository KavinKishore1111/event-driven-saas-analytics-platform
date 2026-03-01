with events as (

    select distinct event_type
    from {{ ref('stg_raw_user_events') }}

),

final as (

    select
        event_type,

        case 
            when event_type in ('payment_success', 'payment_failed') then 'payment'
            when event_type in ('subscription_started', 'subscription_cancelled') then 'subscription'
            when event_type in ('session_start', 'session_end', 'feature_used') then 'activity'
            when event_type = 'user_signup' then 'acquisition'
            else 'other'
        end as event_category,

        case 
            when event_type = 'payment_success' then true
            else false
        end as is_revenue_event,

        case 
            when event_type in ('session_start', 'feature_used') then true
            else false
        end as is_activity_event,

        case 
            when event_type in ('subscription_started', 'subscription_cancelled') then true
            else false
        end as is_subscription_event

    from events

)

select * from final
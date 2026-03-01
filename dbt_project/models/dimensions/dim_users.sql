with signup_events as (

    select
        user_id,
        min(event_timestamp) as signup_timestamp,
        max(acquisition_channel) as acquisition_channel,
        max(country) as country,
        max(device_type) as device_type

    from {{ ref('stg_raw_user_events') }}
    where event_type = 'user_signup'
    group by user_id

),

subscription_events as (

    select
        user_id,
        min(event_timestamp) as first_subscription_date
    from {{ ref('stg_raw_user_events') }}
    where event_type = 'subscription_started'
    group by user_id

),

payment_users as (

    select distinct user_id
    from {{ ref('stg_raw_user_events') }}
    where event_type = 'payment_success'

),

final as (

    select
        s.user_id,

        date(s.signup_timestamp) as signup_date,
        s.acquisition_channel,
        s.country,
        s.device_type,

        case 
            when p.user_id is not null then true
            else false
        end as is_paid_user,

        date(sub.first_subscription_date) as first_subscription_date

    from signup_events s
    left join subscription_events sub
        on s.user_id = sub.user_id
    left join payment_users p
        on s.user_id = p.user_id

)

select * from final
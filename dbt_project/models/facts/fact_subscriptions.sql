with subscription_starts as (

    select
        user_id,
        plan_type,
        event_timestamp as start_timestamp,
        date(event_timestamp) as subscription_start_date

    from {{ ref('stg_raw_user_events') }}
    where event_type = 'subscription_started'

),

subscription_cancels as (

    select
        user_id,
        event_timestamp as cancel_timestamp,
        date(event_timestamp) as subscription_end_date

    from {{ ref('stg_raw_user_events') }}
    where event_type = 'subscription_cancelled'

),
--using window function
ranked_cancels as (

    select
        c.*,
        row_number() over (
            partition by c.user_id
            order by c.cancel_timestamp
        ) as cancel_rank
    from subscription_cancels c

),

ranked_starts as (

    select
        s.*,
        row_number() over (
            partition by s.user_id
            order by s.start_timestamp
        ) as start_rank
    from subscription_starts s

),

joined  as (

    select
        s.user_id,
        s.plan_type,
        s.subscription_start_date,
        c.subscription_end_date,

        case 
            when c.subscription_end_date is null then 'active'
            else 'cancelled'
        end as subscription_status

    from ranked_starts s
    left join ranked_cancels c
        on s.user_id = c.user_id
        and s.start_rank = c.cancel_rank

)

select * from joined 

-- with subscription_starts as (

--     select
--         user_id,
--         plan_type,
--         date(event_timestamp) as subscription_start_date,
--         event_timestamp as start_timestamp

--     from {{ ref('stg_raw_user_events') }}
--     where event_type = 'subscription_started'

-- ),

-- subscription_cancels as (

--     select
--         user_id,
--         date(event_timestamp) as subscription_end_date,
--         event_timestamp as cancel_timestamp

--     from {{ ref('stg_raw_user_events') }}
--     where event_type = 'subscription_cancelled'

-- ),

-- joined as (

--     select
--         s.user_id,
--         s.plan_type,
--         s.subscription_start_date,
--         c.subscription_end_date,

--         case 
--             when c.subscription_end_date is null then 'active'
--             else 'cancelled'
--         end as subscription_status

--     from subscription_starts s
--     left join subscription_cancels c
--         on s.user_id = c.user_id
--         and c.cancel_timestamp > s.start_timestamp

-- )

-- select * from joined
-- getting rows multiplication
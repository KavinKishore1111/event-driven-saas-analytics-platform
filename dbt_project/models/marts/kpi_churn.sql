with monthly_dates as (

    select distinct
        date_trunc('month', date_day)::date as month_start,
        (date_trunc('month', date_day) + interval '1 month')::date as next_month

    from {{ ref('dim_date') }}

),

subscriptions as (

    select
        user_id,
        subscription_start_date,
        subscription_end_date
    from {{ ref('fact_subscriptions') }}

),

beginning_of_month_active as (

    select
        m.month_start,
        count(distinct s.user_id) as active_at_start

    from monthly_dates m
    join subscriptions s
        on s.subscription_start_date <= m.month_start
        and (
            s.subscription_end_date is null
            or s.subscription_end_date > m.month_start
        )

    group by m.month_start

),

monthly_churned as (

    select
        m.month_start,
        count(distinct s.user_id) as churned_users

    from monthly_dates m
    join subscriptions s
        on s.subscription_end_date >= m.month_start
        and s.subscription_end_date < m.next_month
        and s.subscription_start_date <= m.month_start

    group by m.month_start

),

final as (

    select
        b.month_start,
        b.active_at_start,
        coalesce(c.churned_users, 0) as churned_users,

        case
            when b.active_at_start = 0 then 0
            else round(
                coalesce(c.churned_users, 0)::numeric
                / b.active_at_start,
                4
            )
        end as churn_rate

    from beginning_of_month_active b
    left join monthly_churned c
        on b.month_start = c.month_start

)

select *
from final
order by month_start-- with monthly_dates as (

--     select distinct
--         date_trunc('month', date_day)::date as month_start

--     from {{ ref('dim_date') }}

-- ),

-- active_subscriptions as (

--     select
--         user_id,
--         subscription_start_date,
--         subscription_end_date

--     from {{ ref('fact_subscriptions') }}

-- ),

-- beginning_of_month_active as (

--     select
--         m.month_start,
--         count(distinct s.user_id) as active_at_start

--     from monthly_dates m
--     join active_subscriptions s
--         on m.month_start >= s.subscription_start_date
--         and (
--             s.subscription_end_date is null
--             or m.month_start < s.subscription_end_date
--         )

--     group by m.month_start

-- ),

-- monthly_churned as (

--     select
--         date_trunc('month', subscription_end_date)::date as month_start,
--         count(distinct user_id) as churned_users

--     from {{ ref('fact_subscriptions') }}
--     where subscription_end_date is not null
--     group by 1

-- ),

-- final as (

--     select
--         b.month_start,
--         b.active_at_start,
--         coalesce(c.churned_users, 0) as churned_users,

--         case
--             when b.active_at_start = 0 then 0
--             else round(
--                 coalesce(c.churned_users, 0)::numeric
--                 / b.active_at_start,
--                 4
--             )
--         end as churn_rate

--     from beginning_of_month_active b
--     left join monthly_churned c
--         on b.month_start = c.month_start

-- )

-- select *
-- from final
-- order by month_start
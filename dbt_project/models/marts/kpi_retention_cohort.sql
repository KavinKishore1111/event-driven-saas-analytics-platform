with first_subscription as (

    select
        user_id,
        date_trunc('month', min(subscription_start_date))::date as cohort_month
    from {{ ref('fact_subscriptions') }}
    group by user_id

),

date_spine as (

    select
        date_trunc('month', date_day)::date as activity_month
    from {{ ref('dim_date') }}
    group by 1

),

subscription_activity as (

    select
        s.user_id,
        date_trunc('month', d.date_day)::date as activity_month

    from {{ ref('fact_subscriptions') }} s
    join {{ ref('dim_date') }} d
        on d.date_day >= s.subscription_start_date
        and (
            s.subscription_end_date is null
            or d.date_day < s.subscription_end_date
        )

    group by s.user_id, activity_month

),

cohort_activity as (

    select
        f.cohort_month,
        a.activity_month,
        count(distinct a.user_id) as active_users

    from first_subscription f
    join subscription_activity a
        on f.user_id = a.user_id

    group by f.cohort_month, a.activity_month

),

cohort_size as (

    select
        cohort_month,
        count(distinct user_id) as cohort_users
    from first_subscription
    group by cohort_month

),

final as (

    select
        c.cohort_month,
        c.activity_month,
        (extract(year from age(c.activity_month, c.cohort_month)) * 12 +
         extract(month from age(c.activity_month, c.cohort_month))
        ) as month_number,

        c.active_users,
        s.cohort_users,

        round(
            c.active_users::numeric / s.cohort_users,
            4
        ) as retention_rate

    from cohort_activity c
    join cohort_size s
        on c.cohort_month = s.cohort_month

)

select *
from final
order by cohort_month, month_number
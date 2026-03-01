with user_revenue as (

    select
        user_id,
        sum(amount) as total_revenue
    from {{ ref('fact_payments') }}
    group by user_id

),

subscription_lifecycle as (

    select
        user_id,
        min(subscription_start_date) as first_subscription_date,
        max(subscription_end_date) as last_subscription_end_date
    from {{ ref('fact_subscriptions') }}
    group by user_id

),

final as (

    select
        s.user_id,
        s.first_subscription_date,
        s.last_subscription_end_date,

        case
            when s.last_subscription_end_date is not null
                then s.last_subscription_end_date - s.first_subscription_date
            else current_date - s.first_subscription_date
        end as lifetime_days,

        coalesce(r.total_revenue, 0) as total_revenue,

        coalesce(r.total_revenue, 0) as ltv

    from subscription_lifecycle s
    left join user_revenue r
        on s.user_id = r.user_id

)

select *
from final
order by ltv desc
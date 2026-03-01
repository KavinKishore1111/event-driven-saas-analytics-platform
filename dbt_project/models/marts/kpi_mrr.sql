with active_subscriptions as (

    select
        user_id,
        plan_type,
        subscription_start_date,
        subscription_end_date

    from {{ ref('fact_subscriptions') }}

),

date_spine as (

    select date_day
    from {{ ref('dim_date') }}

),

subscription_snapshot as (

    select
        d.date_day,
        s.user_id,
        s.plan_type

    from date_spine d
    join active_subscriptions s
        on d.date_day >= s.subscription_start_date
        and (
            s.subscription_end_date is null
            or d.date_day < s.subscription_end_date
        )

),

joined as (

    select
        ss.date_day,
        ss.user_id,
        ss.plan_type,
        p.price,
        p.billing_cycle,

        case
            when p.billing_cycle = 'monthly'
                then p.price
            when p.billing_cycle = 'yearly'
                then p.price / 12.0
            else 0
        end as normalized_mrr

    from subscription_snapshot ss
    left join {{ ref('dim_plan') }} p
        on ss.plan_type = p.plan_type

),

final as (

    select
        date_day,
        sum(normalized_mrr) as mrr

    from joined
    group by date_day

)

select *
from final
order by date_day
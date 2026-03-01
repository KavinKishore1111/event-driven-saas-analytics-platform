with payments as (

    select
        event_id,
        user_id,
        event_timestamp,
        date(event_timestamp) as payment_date,
        plan_type,
        amount
        

    from {{ ref('stg_raw_user_events') }}
    where event_type = 'payment_success'

),

joined as (

    select
        p.event_id,
        p.user_id,
        p.payment_date,
        d.date_day,
        p.plan_type,
        pl.price,
        pl.billing_cycle,
        p.amount

    from payments p
    left join {{ ref('dim_date') }} d
        on p.payment_date = d.date_day

    left join {{ ref('dim_plan') }} pl
        on p.plan_type = pl.plan_type

)

select * from joined
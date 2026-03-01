with plan_data as (

    select
        plan_type,
        max(amount) as price,
        max(billing_cycle) as billing_cycle

    from {{ ref('stg_raw_user_events') }}
    where plan_type is not null
    group by plan_type

),

final as (

    select
        plan_type,
        price,
        billing_cycle,

        case 
            when plan_type = 'free' then 'free'
            else 'premium'
        end as plan_category

    from plan_data

)

select * from final
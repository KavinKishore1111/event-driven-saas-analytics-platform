with active_days as (

    select
        user_id,
        activity_date

    from {{ ref('fact_user_activity') }}
    where is_active = true

),

date_spine as (

    select date_day
    from {{ ref('dim_date') }}

),

rolling_mau as (

    select
        d.date_day,

        count(distinct a.user_id) as mau

    from date_spine d
    left join active_days a
        on a.activity_date
        between d.date_day - interval '29 days'
        and d.date_day

    group by d.date_day

)

select *
from rolling_mau
order by date_day
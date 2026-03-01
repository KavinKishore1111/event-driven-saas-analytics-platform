with daily_activity as (

    select
        activity_date,
        count(distinct user_id) as dau

    from {{ ref('fact_user_activity') }}
    where is_active = true
    group by activity_date

),

final as (

    select
        d.date_day,
        coalesce(a.dau, 0) as dau

    from {{ ref('dim_date') }} d
    left join daily_activity a
        on d.date_day = a.activity_date

)

select * from final
order by date_day
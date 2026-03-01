with date_spine as (

    select
        generate_series(
            (select min(date(event_timestamp)) from {{ ref('stg_raw_user_events') }}),
            (select max(date(event_timestamp)) from {{ ref('stg_raw_user_events') }}),
            interval '1 day'
        )::date as date_day

),

final as (

    select
        date_day,

        extract(year from date_day) as year,
        extract(month from date_day) as month,
        extract(day from date_day) as day,
        extract(quarter from date_day) as quarter,
        extract(week from date_day) as week,

        case 
            when extract(isodow from date_day) in (6, 7) then true
            else false
        end as is_weekend,

        to_char(date_day, 'YYYY-MM') as year_month

    from date_spine

)

select * from final
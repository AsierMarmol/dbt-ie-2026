with source as (
    select * from {{ source('raw', 'customers') }}
),

renamed as (
    select
        customer_id,
        first_name,
        last_name,
        email,
        phone,
        age,
        gender,
        country,
        state,
        city,
        customer_segment,
        is_active,
        cast(registration_date as date) as registered_on
    from source
)

select * from renamed

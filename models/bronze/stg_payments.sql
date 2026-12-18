with source as (
    select
        payment_id,
        order_id,
        customer_id,
        payment_method,
        amount,
        currency,
        status,
        transaction_id,
        payment_processor,
        payment_date
    from {{ source('raw', 'payments') }}
),

renamed as (
    select
        payment_id,
        order_id,
        customer_id,
        payment_method,
        amount as payment_amount,
        currency,
        status as payment_status,
        transaction_id,
        payment_processor,
        cast(payment_date as timestamp) as payment_at
    from source
)

select * from renamed

with source as (
    select * from {{ source('raw', 'orders') }}
),

renamed as (
    select
        order_id,
        customer_id,
        status as order_status,
        subtotal,
        tax_amount,
        shipping_cost,
        discount_amount,
        total_amount,
        currency,
        payment_method,
        shipping_address_id,
        billing_address_id,
        coupon_code,
        cast(order_date as timestamp) as ordered_at
    from source
)

select * from renamed

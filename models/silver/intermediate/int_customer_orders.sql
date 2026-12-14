with customers as (
    select * from {{ ref('stg_customers') }}
),

orders as (
    select * from {{ ref('stg_orders') }}
),

order_counts as (
    select
        customer_id,
        count(*) as order_count
    from orders
    group by customer_id
)

select
    customers.customer_id,
    customers.customer_segment,
    coalesce(order_counts.order_count, 0) as order_count
from customers
left join order_counts on customers.customer_id = order_counts.customer_id

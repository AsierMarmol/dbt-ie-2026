with source as (
    select * from {{ source('raw', 'products') }}
),

renamed as (
    select
        product_id,
        product_name,
        category_id,
        supplier_id,
        price as product_price,
        cost as product_cost,
        weight_kg,
        dimensions_cm,
        description,
        sku,
        barcode,
        status as product_status,
        is_featured,
        cast(created_date as date) as created_on
    from source
)

select * from renamed

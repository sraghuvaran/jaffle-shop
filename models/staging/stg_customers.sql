with

source as (

    select * from {{ source('test', 'customers') }}

),

renamed as (

    select

        ----------  ids
        customer_id as customer_id,

        ---------- text
        customer_name as customer_name

    from source

)

select * from renamed

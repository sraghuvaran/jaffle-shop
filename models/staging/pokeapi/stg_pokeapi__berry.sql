with source as (
    select * from {{ source('pokeapi', 'berry') }}
)

select
        name,
        url,
        _dlt_load_id
from source

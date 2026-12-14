with source as (
    select * from {{ source('pokeapi', 'pokemon') }}
)

select
        name,
        url,
        _dlt_load_id
from source

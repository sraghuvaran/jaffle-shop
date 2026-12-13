with source as (
    select * from {{ source('zz_sync_health_check', 'events') }}
)

select
        id,
        name,
        updated_at,
        _dlt_load_id
from source

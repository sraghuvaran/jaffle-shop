-- one row per pokemon name, for lookups
select distinct
    name as pokemon_name,
    length(name) as name_length
from {{ ref('stg_pokeapi__pokemon') }}

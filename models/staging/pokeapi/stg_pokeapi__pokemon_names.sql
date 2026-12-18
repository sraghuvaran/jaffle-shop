-- one row per pokemon name, for lookups
select distinct
    name as pokemon_name,
    length(name) as name_length,
    upper(left(name, 1)) as name_initial
from {{ ref('stg_pokeapi__pokemon') }}

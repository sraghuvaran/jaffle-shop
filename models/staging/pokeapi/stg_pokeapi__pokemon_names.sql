-- one row per pokemon name, for lookups
select distinct name as pokemon_name
from {{ ref('stg_pokeapi__pokemon') }}

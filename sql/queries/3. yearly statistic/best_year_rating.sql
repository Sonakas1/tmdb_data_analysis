select extract(year from movies.release_date::DATE) as year, max(movies.vote_average) as rating
from movies
group by year
order by rating DESC
LIMIT 1
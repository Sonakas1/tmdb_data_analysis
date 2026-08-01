select extract(year from movies.release_date::DATE) as year, count(*)
from movies
where extract(year from movies.release_date::DATE)> 2000
group by year
order by year
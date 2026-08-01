select DIV(extract(year from movies.release_date::DATE), 10)*10 as decade, avg(movies.budget)
from movies
group by decade
order by decade
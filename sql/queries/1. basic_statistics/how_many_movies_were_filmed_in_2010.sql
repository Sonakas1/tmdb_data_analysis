select count(*)
from movies
WHERE EXTRACT(YEAR FROM movies.release_date::DATE) = 2010;
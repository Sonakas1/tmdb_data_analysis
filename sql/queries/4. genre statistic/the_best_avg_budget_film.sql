select g.name as genre, avg(m.budget) as avg_budget
from movies as m
join movie_genres as mg on m.id = mg.movie_id
join genres as g on g.id = mg.genre_id
group by genre
order by avg_budget desc
LIMIT 1

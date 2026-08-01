select g.name as genre, avg(vote_average) as avg_rating
from movies as m
join movie_genres as mg on m.id = mg.movie_id
join genres as g on g.id = mg.genre_id
group by genre

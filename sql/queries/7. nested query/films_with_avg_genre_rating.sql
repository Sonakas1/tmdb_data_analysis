with avg_genre_rate as(
	select *, AVG(m.vote_average) OVER(PARTITION BY g.name) AS avg_genre_rating
	from movies as m
	join movie_genres as mg on m.id = mg.movie_id
	join genres as g on g.id = mg.genre_id
)
select *
from avg_genre_rate
where vote_average > avg_genre_rating

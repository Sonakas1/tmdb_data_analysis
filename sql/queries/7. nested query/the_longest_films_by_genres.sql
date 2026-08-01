with avg_genre_rate as(
	select *, max(m.runtime) OVER(PARTITION BY g.name) AS max_runtime
	from movies as m
	join movie_genres as mg on m.id = mg.movie_id
	join genres as g on g.id = mg.genre_id
)
select name as genre, title as movie
from avg_genre_rate
where runtime=max_runtime
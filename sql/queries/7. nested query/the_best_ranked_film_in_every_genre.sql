WITH genre_ratings AS (
    SELECT g.name, m.title, m.vote_average,
           RANK() OVER (PARTITION BY g.name ORDER BY m.vote_average DESC) AS rnk
    FROM genres g
    JOIN movie_genres mg ON g.id = mg.genre_id
    JOIN movies m ON mg.movie_id = m.id
)
SELECT * FROM genre_ratings WHERE rnk = 1;
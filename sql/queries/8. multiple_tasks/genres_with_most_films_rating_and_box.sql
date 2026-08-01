WITH
most_films_genre AS (
    SELECT g.name, COUNT(*) AS films_count
    FROM genres g
    JOIN movie_genres mg ON g.id = mg.genre_id
    GROUP BY g.name
    ORDER BY films_count DESC
    LIMIT 1
),

best_rating_genre AS (
    SELECT g.name, AVG(m.vote_average) AS avg_rating
    FROM genres g
    JOIN movie_genres mg ON g.id = mg.genre_id
    JOIN movies m ON mg.movie_id = m.id
    GROUP BY g.name
    ORDER BY avg_rating DESC
    LIMIT 1
),

most_profitable_genre AS (
    SELECT g.name, AVG(m.revenue - m.budget) AS avg_profit
    FROM genres g
    JOIN movie_genres mg ON g.id = mg.genre_id
    JOIN movies m ON mg.movie_id = m.id
    WHERE m.revenue > 0 AND m.budget > 0
    GROUP BY g.name
    ORDER BY avg_profit DESC
    LIMIT 1
)

SELECT 'Most films' AS metric, name, films_count AS value FROM most_films_genre
UNION ALL
SELECT 'Best rating' AS metric, name, avg_rating AS value FROM best_rating_genre
UNION ALL
SELECT 'Most profitable' AS metric, name, avg_profit AS value FROM most_profitable_genre;

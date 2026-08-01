select c.name as companies, count(distinct g.name) as genres
from movies as m
join movie_genres as mg on m.id = mg.movie_id
join genres as g on g.id = mg.genre_id
join movie_companies as mc on m.id = mc.movie_id
join production_companies as c on c.id = mc.companies_id
group by companies
having count(g.name) > 3

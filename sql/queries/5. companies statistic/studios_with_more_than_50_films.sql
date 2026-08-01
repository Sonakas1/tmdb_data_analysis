select c.name as companies, count(m.title) as movies
from movies as m
join movie_companies as mc on m.id = mc.movie_id
join production_companies as c on c.id = mc.companies_id
group by companies
having count(m.title) > 50
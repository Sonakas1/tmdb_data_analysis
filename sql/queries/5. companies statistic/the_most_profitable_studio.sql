select c.name as companies, sum(m.revenue) as revenue
from movies as m
join movie_companies as mc on m.id = mc.movie_id
join production_companies as c on c.id = mc.companies_id
group by companies
order by revenue desc
limit 1
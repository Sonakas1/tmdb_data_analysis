select *
from movies as m
where m.budget>(select avg(m.budget) from movies as m)
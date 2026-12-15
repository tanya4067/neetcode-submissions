-- Write your query below
select s.id , s.name
from students s
where (s.department_id not in 
(
    select id from departments
))or s.department_id is null
order by s.id;

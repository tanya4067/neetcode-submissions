-- Write your query below
with temp as (SELECT team_id,count(team_id) as team_size
from employee
group by team_id)
select e.employee_id,temp.team_size
from employee e
inner join temp temp
on e.team_id=temp.team_id;

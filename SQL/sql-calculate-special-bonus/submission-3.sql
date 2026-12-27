-- Write your query below
select e.employee_id,
      CASE 
        WHEN e.employee_id%2!=0 and e.name not like 'M%'
        then salary else 0
    end 
    as bonus
    from employees e
    order by e.employee_id asc


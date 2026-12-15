select c.customer_id,c.customer_name from customers c where 
customer_id in (select customer_id from orders where product_name='A')
AND 
customer_id in (select customer_id from orders where product_name='B')
and 
customer_id not in (select customer_id from orders where product_name='C')
order by c.customer_name;
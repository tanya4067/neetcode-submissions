SELECT distinct(t.title)
FROM tv_program tp
INNER JOIN content t
    ON tp.content_id = t.content_id
WHERE tp.program_date::TIMESTAMP >= TIMESTAMP '2020-06-01 00:00:00'
  AND tp.program_date::TIMESTAMP < TIMESTAMP '2020-07-01 00:00:00'
  AND t.kids_content = 'Y'
  AND t.content_type='Movies';
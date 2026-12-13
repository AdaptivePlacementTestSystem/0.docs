BEGIN TRANSACTION READ ONLY;
\echo == R-10 M6/M7 tren phien that (COMPLETED)
SELECT s.stopping_reason, COUNT(*) AS sessions, ROUND(AVG(n.items), 2) AS avg_items, MAX(n.items) AS max_items
FROM test_sessions s JOIN (SELECT session_id, COUNT(*) AS items FROM session_responses GROUP BY 1) n ON n.session_id = s.id
WHERE s.status = 'COMPLETED' GROUP BY ROLLUP (s.stopping_reason);
\echo == Phan bo trang thai phien
SELECT status, stopping_reason, COUNT(*) FROM test_sessions GROUP BY 1,2 ORDER BY 1,2;
\echo == Phien cua SV-DEMO-001 (dung cho IDOR R-11)
SELECT s.id FROM test_sessions s JOIN student_profiles sp ON sp.user_id=s.student_id WHERE sp.student_code='SV-DEMO-001' AND s.status='COMPLETED' LIMIT 1;
ROLLBACK;

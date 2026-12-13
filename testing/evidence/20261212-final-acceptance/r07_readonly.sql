BEGIN TRANSACTION READ ONLY;
\echo == R-07 jobs
SELECT b.id, b.name, b.skill, b.cefr_target, b.status AS batch_status, b.requested_count, j.kind, j.status, j.attempts, left(coalesce(j.last_error,''),60) AS last_error,
       ROUND(EXTRACT(EPOCH FROM (j.updated_at - j.created_at))::numeric, 2) AS seconds, j.created_at
FROM item_batch_jobs j JOIN item_batches b ON b.id = j.batch_id
WHERE b.source = 'AI_GENERATED' ORDER BY j.created_at;
ROLLBACK;

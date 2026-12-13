BEGIN TRANSACTION READ ONLY;
\echo == R-07 tat ca job lo AI 10 cau
SELECT b.name, j.kind, j.status, j.attempts, coalesce(j.last_error,'') AS last_error,
       ROUND(EXTRACT(EPOCH FROM (j.updated_at - j.created_at))::numeric, 2) AS seconds
FROM item_batch_jobs j JOIN item_batches b ON b.id = j.batch_id
WHERE b.source = 'AI_GENERATED' AND b.requested_count = 10 ORDER BY j.created_at;
\echo == R-07 tong hop GENERATE DONE theo nhom j.attempts
SELECT CASE WHEN j.attempts = 1 THEN 'j.attempts=1' ELSE 'j.attempts>1' END AS nhom, COUNT(*) AS so_lo,
       percentile_cont(0.5) WITHIN GROUP (ORDER BY EXTRACT(EPOCH FROM (j.updated_at - j.created_at))) AS trung_vi_s,
       MIN(ROUND(EXTRACT(EPOCH FROM (j.updated_at - j.created_at))::numeric,2)) AS min_s, MAX(ROUND(EXTRACT(EPOCH FROM (j.updated_at - j.created_at))::numeric,2)) AS max_s
FROM item_batch_jobs j JOIN item_batches b ON b.id=j.batch_id
WHERE b.source='AI_GENERATED' AND b.requested_count=10 AND j.kind='GENERATE' AND j.status='DONE' GROUP BY 1 ORDER BY 1;
\echo == R-07 CHECK DONE
SELECT COUNT(*) AS so_lo, percentile_cont(0.5) WITHIN GROUP (ORDER BY EXTRACT(EPOCH FROM (j.updated_at - j.created_at))) AS trung_vi_s
FROM item_batch_jobs j JOIN item_batches b ON b.id=j.batch_id WHERE b.source='AI_GENERATED' AND b.requested_count=10 AND j.kind='CHECK' AND j.status='DONE';
\echo == R-08 (1) tren 5 lo
WITH sample_items AS (
  SELECT i.id, i.batch_id, i.status FROM items i JOIN item_batches b ON b.id = i.batch_id
  WHERE b.source = 'AI_GENERATED' AND b.id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573','64e16265-0157-4a6a-95e0-575948786f56','10c6ede1-c7a8-44cf-b881-30491d00b358','587ace77-9240-4aee-ab70-15fc4d2bd32c')
), g5_latest AS (
  SELECT DISTINCT ON (r.item_id) r.item_id, r.level, r.reason_codes FROM item_check_results r JOIN sample_items s ON s.id = r.item_id
  WHERE r.checkpoint = 'C1' AND 'INDEPENDENT_ANSWER_CHECKED' = ANY(r.reason_codes) ORDER BY r.item_id, r.checked_at DESC
)
SELECT COUNT(DISTINCT s.batch_id) AS so_lo, COUNT(*) AS total_items,
  COUNT(*) FILTER (WHERE s.status = 'AI_REJECTED') AS hard_rejected_t1_t2,
  COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'PASS') AS c1_g5_passed,
  COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'SOFT') AS g5_mismatch_soft,
  COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.item_id IS NULL) AS missing_g5,
  ROUND(100.0 * COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'PASS') / NULLIF(COUNT(*),0), 2) AS pass_rate_pct
FROM sample_items s LEFT JOIN g5_latest g ON g.item_id = s.id;
\echo == R-08 theo lo / trang thai
SELECT b.name, i.status, COUNT(*) FROM items i JOIN item_batches b ON b.id=i.batch_id WHERE b.id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573','64e16265-0157-4a6a-95e0-575948786f56','10c6ede1-c7a8-44cf-b881-30491d00b358','587ace77-9240-4aee-ab70-15fc4d2bd32c') GROUP BY 1,2 ORDER BY 1,2;
\echo == R-08 (2) phan bo co C1
SELECT r.checkpoint, r.level, unnest(r.reason_codes) AS reason_code, COUNT(*) AS cnt
FROM item_check_results r JOIN items i ON i.id = r.item_id
WHERE i.batch_id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573','64e16265-0157-4a6a-95e0-575948786f56','10c6ede1-c7a8-44cf-b881-30491d00b358','587ace77-9240-4aee-ab70-15fc4d2bd32c') AND r.checkpoint = 'C1' GROUP BY 1,2,3 ORDER BY 1,2,3;
ROLLBACK;

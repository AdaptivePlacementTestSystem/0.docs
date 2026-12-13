BEGIN TRANSACTION READ ONLY;
\echo == R-08 (1)
WITH sample_items AS (
  SELECT i.id, i.batch_id, i.status FROM items i JOIN item_batches b ON b.id = i.batch_id
  WHERE b.source = 'AI_GENERATED' AND b.id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573')
), g5_latest AS (
  SELECT DISTINCT ON (r.item_id) r.item_id, r.level, r.reason_codes FROM item_check_results r JOIN sample_items s ON s.id = r.item_id
  WHERE r.checkpoint = 'C1' AND 'INDEPENDENT_ANSWER_CHECKED' = ANY(r.reason_codes) ORDER BY r.item_id, r.checked_at DESC
)
SELECT COUNT(*) AS total_items,
  COUNT(*) FILTER (WHERE s.status = 'AI_REJECTED') AS hard_rejected_t1_t2,
  COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'PASS') AS c1_g5_passed,
  COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'SOFT') AS g5_mismatch_soft,
  COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.item_id IS NULL) AS missing_g5,
  ROUND(100.0 * COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'PASS') / NULLIF(COUNT(*),0), 2) AS pass_rate_pct
FROM sample_items s LEFT JOIN g5_latest g ON g.item_id = s.id;
\echo == R-08 per batch / status
SELECT b.name, i.status, COUNT(*) FROM items i JOIN item_batches b ON b.id=i.batch_id
WHERE b.id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573') GROUP BY 1,2 ORDER BY 1,2;
\echo == R-08 (2) distribution
SELECT r.checkpoint, r.level, unnest(r.reason_codes) AS reason_code, COUNT(*) AS cnt
FROM item_check_results r JOIN items i ON i.id = r.item_id
WHERE i.batch_id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573') AND r.checkpoint = 'C1'
GROUP BY 1,2,3 ORDER BY 1,2,3;
\echo == R-08 check rows per item
SELECT COUNT(*) rows, COUNT(DISTINCT r.item_id) items FROM item_check_results r JOIN items i ON i.id=r.item_id
WHERE i.batch_id IN ('7a824886-7088-4242-a605-6c7c9327aaf5','5bb47554-94ea-4493-862c-7e111494cd8c','8c199dc7-85c8-4733-bc61-71a9b0f51573') AND r.checkpoint='C1';
\echo == R-03 (1)
SELECT skill, cefr_target, COUNT(*) AS n, MIN(irt_b) AS b_min, MAX(irt_b) AS b_max
FROM items WHERE status = 'FINAL_APPROVED' GROUP BY ROLLUP (skill, cefr_target) ORDER BY 1, 2;
\echo == R-03 (2)
SELECT COUNT(*) FILTER (WHERE e.item_id IS NULL) AS missing_explanation,
       COUNT(*) FILTER (WHERE e.item_id IS NOT NULL AND COALESCE(trim(e.content), '') = '') AS empty_explanation,
       COUNT(*) FILTER (WHERE e.content ~ '^\s*\{') AS json_format, COUNT(*) AS final_approved
FROM items i LEFT JOIN explanations e ON e.item_id = i.id WHERE i.status = 'FINAL_APPROVED';
\echo == R-03 (3)
SELECT b.name, b.source, COUNT(i.*) AS final_items, COUNT(e.*) AS with_explanation
FROM item_batches b JOIN items i ON i.batch_id = b.id AND i.status = 'FINAL_APPROVED'
LEFT JOIN explanations e ON e.item_id = i.id GROUP BY 1, 2 ORDER BY 3 DESC;
ROLLBACK;

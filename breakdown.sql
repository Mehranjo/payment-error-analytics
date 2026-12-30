WITH failures AS (
  SELECT provider, stage, coalesce(nullif(trim(code), ''), 'Unknown') AS reason,
         count(*) AS hits
  FROM attempts WHERE success = 0 GROUP BY provider, stage, reason
), traffic AS (
  SELECT provider, stage, count(*) AS total FROM attempts GROUP BY provider, stage
)
SELECT provider, stage, reason, hits, total,
       round(100.0 * hits / total, 2) AS incident_pct,
       round(100.0 * hits / sum(hits) OVER (PARTITION BY provider,stage), 2) AS mix_pct
FROM failures JOIN traffic USING(provider, stage)
ORDER BY hits DESC, provider, stage, reason;

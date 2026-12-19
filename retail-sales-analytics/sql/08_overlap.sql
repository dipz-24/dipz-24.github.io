-- Compare annual sheets using all fields except the sheet label.
WITH matches AS (
 SELECT * EXCLUDE(sheet_year) FROM raw WHERE sheet_year='Year 2009-2010'
 INTERSECT ALL
 SELECT * EXCLUDE(sheet_year) FROM raw WHERE sheet_year='Year 2010-2011'
)
SELECT count(*) matched_lines,
 round(sum(revenue) FILTER (WHERE is_cancellation=0 AND quantity>0 AND unit_price>0),2) gross_overlap_gbp
FROM matches;

-- =====================================================================
-- Credit Risk Capstone | SQL analysis (SQLite; portable to MySQL/Postgres with minor changes)
-- Data: UCI Statlog German Credit (1,000 real loans). Amounts in Deutsche Marks (DM).
-- is_default = 1 means the loan turned out bad.
-- Skills shown: aggregation, CASE, HAVING, CTE, window functions (RANK, running totals), conditional pivot.
-- =====================================================================

-- Q1. Portfolio overview: loans, exposure, average loan, default rate
SELECT COUNT(*)                                  AS loans,
       SUM(amount)                               AS total_exposure_dm,
       ROUND(AVG(amount), 0)                     AS avg_loan_dm,
       SUM(is_default)                           AS defaults,
       ROUND(100.0 * AVG(is_default), 1)         AS default_rate_pct
FROM loans;

-- Q2. Default rate by checking-account status
SELECT status,
       COUNT(*)                                  AS loans,
       SUM(is_default)                           AS defaults,
       ROUND(100.0 * AVG(is_default), 1)         AS default_rate_pct,
       ROUND(AVG(amount), 0)                     AS avg_loan_dm
FROM loans
GROUP BY status
ORDER BY status;

-- Q3. Default rate by loan purpose (segments with at least 20 loans)
SELECT purpose,
       COUNT(*)                                  AS loans,
       ROUND(100.0 * AVG(is_default), 1)         AS default_rate_pct,
       ROUND(100.0 * SUM(amount) / (SELECT SUM(amount) FROM loans), 1) AS share_of_exposure_pct
FROM loans
GROUP BY purpose
HAVING COUNT(*) >= 20
ORDER BY default_rate_pct DESC;

-- Q4. Default rate by loan duration band
SELECT duration_band,
       COUNT(*)                                  AS loans,
       ROUND(100.0 * AVG(is_default), 1)         AS default_rate_pct,
       ROUND(AVG(amount), 0)                     AS avg_loan_dm
FROM loans
GROUP BY duration_band
ORDER BY duration_band;

-- Q5. Default rate by loan amount band
SELECT amount_band,
       COUNT(*)                                  AS loans,
       ROUND(100.0 * AVG(is_default), 1)         AS default_rate_pct
FROM loans
GROUP BY amount_band
ORDER BY amount_band;

-- Q6. Count-based vs money-based default rate by purpose (is the big money riskier?)
SELECT purpose,
       ROUND(100.0 * AVG(is_default), 1)                                   AS default_rate_by_count_pct,
       ROUND(100.0 * SUM(CASE WHEN is_default = 1 THEN amount END) / SUM(amount), 1) AS default_rate_by_amount_pct
FROM loans
GROUP BY purpose
HAVING COUNT(*) >= 20
ORDER BY default_rate_by_amount_pct DESC;

-- Q7. Where is the lost money? Defaulted exposure by purpose with a running share (Pareto)
WITH lost AS (
    SELECT purpose, SUM(CASE WHEN is_default = 1 THEN amount ELSE 0 END) AS defaulted_dm
    FROM loans
    GROUP BY purpose
)
SELECT purpose,
       defaulted_dm,
       ROUND(100.0 * defaulted_dm / SUM(defaulted_dm) OVER (), 1) AS share_of_losses_pct,
       ROUND(100.0 * SUM(defaulted_dm) OVER (ORDER BY defaulted_dm DESC)
                   / SUM(defaulted_dm) OVER (), 1)                AS cumulative_share_pct
FROM lost
ORDER BY defaulted_dm DESC;

-- Q8. Simple red-flag scorecard (CTE): default rate by number of risk flags
WITH flagged AS (
    SELECT loan_id, is_default,
           (status = '1. < 0 DM')                                          AS low_checking,
           (duration > 24)                                                 AS long_term,
           (savings = '1. < 100 DM')                                       AS low_savings,
           (employment_duration IN ('1. Unemployed', '2. < 1 year'))       AS short_employment,
           (credit_history = 'Past delays')                                AS past_delays
    FROM loans
),
scored AS (
    SELECT is_default,
           low_checking + long_term + low_savings + short_employment + past_delays AS red_flags
    FROM flagged
)
SELECT red_flags,
       COUNT(*)                                  AS loans,
       ROUND(100.0 * AVG(is_default), 1)         AS default_rate_pct
FROM scored
GROUP BY red_flags
ORDER BY red_flags;

-- Q9. Age band x housing (own vs rent): loans and default rate per cell (conditional aggregation)
--     Counts are shown next to rates because small cells give unreliable percentages.
SELECT age_band,
       SUM(housing = 'own')                                                      AS own_loans,
       ROUND(100.0 * AVG(CASE WHEN housing = 'own'  THEN is_default END), 1)     AS own_default_pct,
       SUM(housing = 'rent')                                                     AS rent_loans,
       ROUND(100.0 * AVG(CASE WHEN housing = 'rent' THEN is_default END), 1)     AS rent_default_pct
FROM loans
WHERE housing IN ('own', 'rent')
GROUP BY age_band
ORDER BY age_band;

-- Q10. Ten riskiest purpose x checking-status segments (at least 15 loans), ranked
WITH seg AS (
    SELECT purpose, status,
           COUNT(*)                              AS loans,
           ROUND(100.0 * AVG(is_default), 1)     AS default_rate_pct
    FROM loans
    GROUP BY purpose, status
    HAVING COUNT(*) >= 15
),
ranked AS (
    SELECT *, RANK() OVER (ORDER BY default_rate_pct DESC, loans DESC) AS risk_rank
    FROM seg
)
SELECT risk_rank, purpose, status, loans, default_rate_pct
FROM ranked
WHERE risk_rank <= 10
ORDER BY risk_rank;

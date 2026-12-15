# SQL results (credit-risk capstone)

### Q1. Portfolio overview: loans, exposure, average loan, default rate

| loans | total_exposure_dm | avg_loan_dm | defaults | default_rate_pct |
|---|---|---|---|---|
| 1000 | 3271258 | 3271.0 | 300 | 30.0 |

### Q2. Default rate by checking-account status

| status | loans | defaults | default_rate_pct | avg_loan_dm |
|---|---|---|---|---|
| 1. < 0 DM | 274 | 135 | 49.3 | 3175.0 |
| 2. 0-200 DM | 269 | 105 | 39.0 | 3828.0 |
| 3. >= 200 DM | 63 | 14 | 22.2 | 2178.0 |
| 4. No checking account | 394 | 46 | 11.7 | 3133.0 |

### Q3. Default rate by loan purpose (segments with at least 20 loans)

| purpose | loans | default_rate_pct | share_of_exposure_pct |
|---|---|---|---|
| Education | 50 | 44.0 | 4.9 |
| Car (new) | 234 | 38.0 | 21.9 |
| Repairs | 22 | 36.4 | 1.8 |
| Business | 97 | 35.1 | 12.3 |
| Furniture / equipment | 181 | 32.0 | 17.0 |
| Radio / television | 280 | 22.1 | 21.3 |
| Car (used) | 103 | 16.5 | 16.9 |

### Q4. Default rate by loan duration band

| duration_band | loans | default_rate_pct | avg_loan_dm |
|---|---|---|---|
| 1. <= 12 months | 359 | 21.2 | 1811.0 |
| 2. 13-24 months | 411 | 29.7 | 2924.0 |
| 3. 25-36 months | 143 | 39.9 | 5274.0 |
| 4. > 36 months | 87 | 51.7 | 7646.0 |

### Q5. Default rate by loan amount band

| amount_band | loans | default_rate_pct |
|---|---|---|
| 1. < 1,500 | 306 | 28.8 |
| 2. 1,500-3,000 | 314 | 24.8 |
| 3. 3,000-6,000 | 231 | 28.6 |
| 4. > 6,000 | 149 | 45.6 |

### Q6. Count-based vs money-based default rate by purpose (is the big money riskier?)

| purpose | default_rate_by_count_pct | default_rate_by_amount_pct |
|---|---|---|
| Business | 35.1 | 47.4 |
| Education | 44.0 | 45.0 |
| Car (new) | 38.0 | 43.0 |
| Furniture / equipment | 32.0 | 38.1 |
| Repairs | 36.4 | 37.2 |
| Car (used) | 16.5 | 25.2 |
| Radio / television | 22.1 | 24.7 |

### Q7. Where is the lost money? Defaulted exposure by purpose with a running share (Pareto)

| purpose | defaulted_dm | share_of_losses_pct | cumulative_share_pct |
|---|---|---|---|
| Car (new) | 308231 | 26.1 | 26.1 |
| Furniture / equipment | 211439 | 17.9 | 44.0 |
| Business | 191163 | 16.2 | 60.2 |
| Radio / television | 172373 | 14.6 | 74.8 |
| Car (used) | 139296 | 11.8 | 86.5 |
| Education | 71591 | 6.1 | 92.6 |
| Others | 57830 | 4.9 | 97.5 |
| Repairs | 22329 | 1.9 | 99.4 |
| Domestic appliances | 6284 | 0.5 | 99.9 |
| Retraining | 902 | 0.1 | 100.0 |

### Q8. Simple red-flag scorecard (CTE): default rate by number of risk flags

| red_flags | loans | default_rate_pct |
|---|---|---|
| 0 | 189 | 13.2 |
| 1 | 361 | 21.3 |
| 2 | 302 | 37.1 |
| 3 | 128 | 54.7 |
| 4 | 20 | 80.0 |

### Q9. Age band x housing (own vs rent): loans and default rate per cell (conditional aggregation)

| age_band | own_loans | own_default_pct | rent_loans | rent_default_pct |
|---|---|---|---|---|
| 1. < 25 | 75 | 41.3 | 69 | 40.6 |
| 2. 25-34 | 317 | 29.3 | 62 | 48.4 |
| 3. 35-44 | 185 | 20.0 | 31 | 22.6 |
| 4. 45-54 | 88 | 18.2 | 9 | 11.1 |
| 5. 55+ | 48 | 18.8 | 8 | 50.0 |

### Q10. Ten riskiest purpose x checking-status segments (at least 15 loans), ranked

| risk_rank | purpose | status | loans | default_rate_pct |
|---|---|---|---|---|
| 1 | Car (new) | 1. < 0 DM | 78 | 53.8 |
| 2 | Business | 1. < 0 DM | 15 | 53.3 |
| 3 | Car (new) | 2. 0-200 DM | 60 | 51.7 |
| 4 | Radio / television | 1. < 0 DM | 54 | 50.0 |
| 5 | Furniture / equipment | 2. 0-200 DM | 39 | 46.2 |
| 6 | Furniture / equipment | 1. < 0 DM | 72 | 41.7 |
| 7 | Business | 2. 0-200 DM | 40 | 35.0 |
| 8 | Car (used) | 1. < 0 DM | 26 | 34.6 |
| 9 | Radio / television | 2. 0-200 DM | 75 | 29.3 |
| 10 | Car (used) | 2. 0-200 DM | 21 | 28.6 |

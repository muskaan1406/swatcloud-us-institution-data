# Week 4 Evidence: Reconciliation and Coverage

Swatcloud Internship | Data Analytics with AI | Herzing College Toronto
Deliverable: Reconciled U.S. enrollment extract and state/city coverage report
Headcount is for reported campuses only and is partial where campuses are missing.

## Summary

| Metric | Value |
| --- | --- |
| Enrollment extract rows | 1203 |
| Campuses in extract | 401 |
| Reporting years | 2023, 2024, 2025 |
| Reconciliation checks passed | 10 |
| Reconciliation checks failed | 0 |

## Reconciliation checks (Script 12)

| check | status | detail |
| --- | --- | --- |
| Extract rows equal staging enrollment rows | PASS | 1203 vs 1203 |
| Extract rows with no institution, city, region or type | PASS | 0 rows |
| Duplicate campus + year rows | PASS | 0 rows |
| Campuses with all 3 reporting years | PASS | 0 incomplete |
| Year totals agree by state, city and institution | PASS | totals: 869235, 863319, 905675 |
| Year totals match Week 2 import summary | PASS | Week 2: 869235, 863319, 905675 |
| 2024 fixture institution_count (12 cities) | PASS | 0 mismatches |
| 2024 fixture campus_count (12 cities) | PASS | 0 mismatches |
| 2024 fixture campuses_reporting (12 cities) | PASS | 0 mismatches |
| 2024 fixture observed_headcount (12 cities) | PASS | 0 mismatches |

## State coverage by year (Script 13)

| region | reporting_year | institutions | campuses | campuses_reporting | observed_headcount | campuses_missing | coverage_pct | total_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CA | 2023 | 50 | 77 | 71 | 158460 | 6 | 92.2 | partial: 6 campus(es) missing |
| CA | 2024 | 50 | 77 | 67 | 154218 | 10 | 87.0 | partial: 10 campus(es) missing |
| CA | 2025 | 50 | 77 | 71 | 151536 | 6 | 92.2 | partial: 6 campus(es) missing |
| IL | 2023 | 62 | 79 | 72 | 184895 | 7 | 91.1 | partial: 7 campus(es) missing |
| IL | 2024 | 62 | 79 | 71 | 185353 | 8 | 89.9 | partial: 8 campus(es) missing |
| IL | 2025 | 62 | 79 | 74 | 197239 | 5 | 93.7 | partial: 5 campus(es) missing |
| MA | 2023 | 38 | 51 | 45 | 104987 | 6 | 88.2 | partial: 6 campus(es) missing |
| MA | 2024 | 38 | 51 | 48 | 104390 | 3 | 94.1 | partial: 3 campus(es) missing |
| MA | 2025 | 38 | 51 | 49 | 116161 | 2 | 96.1 | partial: 2 campus(es) missing |
| NY | 2023 | 49 | 64 | 58 | 143134 | 6 | 90.6 | partial: 6 campus(es) missing |
| NY | 2024 | 49 | 64 | 59 | 148539 | 5 | 92.2 | partial: 5 campus(es) missing |
| NY | 2025 | 49 | 64 | 58 | 140830 | 6 | 90.6 | partial: 6 campus(es) missing |
| TX | 2023 | 48 | 61 | 54 | 116070 | 7 | 88.5 | partial: 7 campus(es) missing |
| TX | 2024 | 48 | 61 | 56 | 110750 | 5 | 91.8 | partial: 5 campus(es) missing |
| TX | 2025 | 48 | 61 | 58 | 125331 | 3 | 95.1 | partial: 3 campus(es) missing |
| WA | 2023 | 53 | 69 | 63 | 161689 | 6 | 91.3 | partial: 6 campus(es) missing |
| WA | 2024 | 53 | 69 | 60 | 160069 | 9 | 87.0 | partial: 9 campus(es) missing |
| WA | 2025 | 53 | 69 | 63 | 174578 | 6 | 91.3 | partial: 6 campus(es) missing |

## City coverage trend, coverage % by year (Script 13)

| region | city | 2023 | 2024 | 2025 |
| --- | --- | --- | --- | --- |
| CA | Los Angeles | 100.0 | 88.9 | 88.9 |
| CA | San Jose | 85.4 | 85.4 | 95.1 |
| IL | Chicago | 92.9 | 83.3 | 95.2 |
| IL | Peoria | 89.2 | 97.3 | 91.9 |
| MA | Boston | 85.2 | 92.6 | 100.0 |
| MA | Worcester | 91.7 | 95.8 | 91.7 |
| NY | Buffalo | 92.0 | 96.0 | 100.0 |
| NY | New York | 89.7 | 89.7 | 84.6 |
| TX | Austin | 89.3 | 96.4 | 96.4 |
| TX | Dallas | 87.9 | 87.9 | 93.9 |
| WA | Seattle | 93.1 | 89.7 | 93.1 |
| WA | Spokane | 90.0 | 85.0 | 90.0 |

## Findings and decisions (fix log)

| # | Finding | Result | Decision |
| --- | --- | --- | --- |
| 1 | One headcount column, no fall vs 12-month split | Single headcount column | Labelled as headcount; nothing substituted |
| 2 | Year totals across state, city and institution | All levels agree and match Week 2 summary | No change needed |
| 3 | 2024 city counts vs expected fixture | 0 mismatches on 4 metrics for 12 cities | No change needed |
| 4 | Every state is partial in 2024 (40 campuses missing) | CA 87.0%, WA 87.0%, IL 89.9%, TX 91.8%, NY 92.2%, MA 94.1% | Headcount labelled as reported campuses only (partial) |
| 5 | Coverage swings between years | Los Angeles 100.0 then 88.9; Chicago 92.9, 83.3, 95.2 | Kept as findings for the Week 5 rerun |


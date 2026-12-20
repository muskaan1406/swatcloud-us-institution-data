# Week 2 Evidence: Import Log, QA Results and Fix Log

Swatcloud Internship | Data Analytics with AI | Herzing College Toronto
Deliverable: Repeatable U.S. staging tables with source IDs and reporting years

## Fix log

| # | Issue | Cause | Fix |
| --- | --- | --- | --- |
| 1 | Script printed nothing when run as .\06_ingest_staging.py | Run without python, so it never executed | Ran python 06_ingest_staging.py |
| 2 | Script missing from the Week 2 scripts folder | Saved in the Week 1 scripts folder by mistake | Moved the file with Move-Item |
| 3 | Script needs ..\raw_data, which Week 2 did not have | Raw files only existed in the Week 1 folder | Copied raw_data into swatcloud_week2 |

## Import log (row counts, source IDs, reporting years)

| table_name | source_file | rows_in_file | us_rows_loaded | distinct_source_ids | reporting_years | import_batch | imported_at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stg_us_institutions | institutions.csv | 600 | 300 | 300 |  | WK2-20261213-081832 | 2026-12-13 08:18:32 |
| stg_us_campuses | campuses.csv | 796 | 401 | 401 |  | WK2-20261213-081832 | 2026-12-13 08:18:32 |
| stg_us_campus_enrollment | campus_enrollment.csv | 2388 | 1203 | 1203 | 2023,2024,2025 | WK2-20261213-081832 | 2026-12-13 08:18:32 |

## Staging QA results (11 checks)

| check | status | detail |
| --- | --- | --- |
| Institutions: unique source_id | PASS | 300 rows |
| Campuses: unique source_id | PASS | 401 rows |
| Enrollment: unique source_id (campus + year) | PASS | 1203 rows |
| Campuses with no matching institution | PASS | 0 orphans |
| Enrollment rows with no matching campus | PASS | 0 orphans |
| Campuses with no enrollment rows | PASS | 0 campuses |
| Campuses with all 3 reporting years | PASS | 0 campuses incomplete |
| Enrollment rows missing reporting_year | PASS | 0 rows |
| Reported rows with no headcount | PASS | 0 rows |
| Not-reported rows that still have headcount | PASS | 0 rows |
| 2024 reported campuses match Week 1 (361) | PASS | 361 reported |

## Import summary by reporting year (headcount = reported campuses only, partial)

| reporting_year | rows_loaded | campuses_reported | observed_headcount_reported_only | campuses_missing | coverage_pct |
| --- | --- | --- | --- | --- | --- |
| 2023.0 | 401.0 | 363.0 | 869235.0 | 38.0 | 90.5 |
| 2024.0 | 401.0 | 361.0 | 863319.0 | 40.0 | 90.0 |
| 2025.0 | 401.0 | 373.0 | 905675.0 | 28.0 | 93.0 |

## Repeatability check (data fingerprints across runs)

| run_at | table_name | fingerprint |
| --- | --- | --- |
| 2026-12-13 08:18:25 | stg_us_institutions | 8bfd551a55fe0f7d4395c6f8abdd1f17 |
| 2026-12-13 08:18:25 | stg_us_campuses | 8e9e6b75115ca0a6f203258ceef581b8 |
| 2026-12-13 08:18:25 | stg_us_campus_enrollment | 6c150dfdad4a0f0aba4272734c1456dc |
| 2026-12-13 08:18:37 | stg_us_institutions | 8bfd551a55fe0f7d4395c6f8abdd1f17 |
| 2026-12-13 08:18:37 | stg_us_campuses | 8e9e6b75115ca0a6f203258ceef581b8 |
| 2026-12-13 08:18:37 | stg_us_campus_enrollment | 6c150dfdad4a0f0aba4272734c1456dc |


# Week 1 Source Inventory — U.S. Institution Data
**Intern:** Muskaan Fatima
**Date completed:** 2026-12-03
**Supervisor review due:** End of Week 1

---

## 1. Primary Data Source
- **Source:** Swatcloud synthetic starter dataset (fictional)
- **Files used:** institutions.csv, campuses.csv, campus_enrollment.csv, programs.csv
- **Coverage:** 300 US institutions, 401 US campuses, AY 2024 enrollment
- **Note:** All institution names and enrollment figures are synthetic.
  Do NOT use for real market estimates or institution outreach.

## 2. U.S. Institution Count
- Total US institutions (DISTINCT): 300
- By type: public_college (103), private_career_college (99), university (98)
- States covered: IL, WA, CA, NY, TX, MA (top 6)

## 3. Campus Geography
- Total US campuses: 401
- Distinct institution_ids: 300
- Inflation if campus rows used instead: 101 extra (must use nunique)
- Institutions with campuses in more than 1 city: 53

## 4. Enrollment Coverage (AY 2024)
- Campuses with reported data: 361 (90.0%)
- Campuses with MISSING data: 40 (10.0%)
- Highest gap city: Chicago (7 missing, 83.3% coverage)
- Best covered city: Peoria (1 missing, 97.3% coverage)

## 5. QA Validation Result
- Fixture file: expected_2024_city_rollups.csv
- Cities validated: 12
- Metrics checked: institution_count, campus_count,
  campuses_reporting, observed_headcount
- Result: ALL COUNTS MATCH. Week 1 validation PASSED.

## 6. Critical Data Rules Confirmed
- Always use DISTINCT institution_id (nunique), never campus row count
- Never substitute FTE or completions for missing headcount
- Multi-city institutions (53) appear in both city rollups but
  institution total stays 300 (deduplicated)
- Label partial totals clearly in all outputs

## 7. Real-World Source (for production use)
- NCES IPEDS: https://nces.ed.gov/ipeds/
- Latest release: January 6, 2026
- APA 7 reference:
  National Center for Education Statistics. (2026). Integrated
  Postsecondary Education Data System (IPEDS) [Data set].
  U.S. Department of Education. https://nces.ed.gov/ipeds/

## 8. Files Produced This Week
- us_institution_type_inventory.csv (36 rows)
- us_multicity_institutions.csv
- us_missing_2024_headcount.csv (40 rows)
- us_city_rollup_my_counts.csv
- week1_source_inventory.md (this file)
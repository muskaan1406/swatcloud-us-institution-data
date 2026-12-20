# Week 3 Evidence: Cleaning Checks and Fix Log

Swatcloud Internship | Data Analytics with AI | Herzing College Toronto
Deliverable: Clean U.S. institution and campus records with type and geography checks

## Summary

| Metric | Value |
| --- | --- |
| Clean institutions | 300 |
| Clean campuses | 401 |
| Flagged records | 0 |
| Campus groups sharing institution + city + region | 44 |
| Of those, groups with identical 2023-2025 headcounts (possible duplicates) | 0 |
| Institutions whose primary city/region matches none of their campuses | 0 |

## Cleaning and validation checks (Script 09)

| check | rows_affected | action |
| --- | --- | --- |
| institutions with missing institution_id | 0 | flagged |
| institutions with missing institution_name | 0 | flagged |
| institutions with missing institution_type | 0 | flagged |
| campuses with missing campus_id | 0 | flagged |
| campuses with missing institution_id | 0 | flagged |
| campuses with missing city | 0 | flagged |
| campuses with missing region | 0 | flagged |
| duplicate institution_id | 0 | flagged |
| same institution_name on different IDs | 0 | review |
| duplicate campus_id | 0 | flagged |
| campuses sharing institution + city + region | 92 | review (can be valid) |
| institutions with unexpected institution_type | 0 | flagged |
| campuses with region not a U.S. state | 0 | flagged |
| city names differing only by upper/lower case | 0 | review |
| campuses with no matching institution | 0 | flagged |
| institutions with no campus | 0 | flagged |

## Flagged records

No flagged records: 0 rows.

## Possible duplicate campuses (Script 10)

None: no group of same-city campuses has identical 2023 to 2025 headcounts.

## Findings and decisions (fix log)

| # | Finding | Result | Decision |
| --- | --- | --- | --- |
| 1 | 92 campus rows share institution, city and region (44 groups: 40 pairs, 4 triples) | No group has identical headcounts; all 44 differ | Valid separate campuses; all 401 kept |
| 2 | Extra spaces and upper/lower case differences in text fields | 0 rows changed | No change needed |
| 3 | Institution type values | 0 unexpected or missing types | No change needed |
| 4 | Campus regions and primary location | 0 invalid regions; 0 primary location mismatches | No change needed |
| 5 | Duplicate and orphan records | 0 duplicate IDs; 0 orphan campuses; 0 institutions without a campus | No change needed |
| 6 | split_group field (train 180, validation 40, test 40, score 40) | Present in all 300 institutions | Kept unchanged, not used in cleaning; purpose to confirm with supervisor |


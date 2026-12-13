import pandas as pd

camp   = pd.read_csv("../raw_data/campuses.csv")
enroll = pd.read_csv("../raw_data/campus_enrollment.csv")
qa     = pd.read_csv("../raw_data/expected_2024_city_rollups.csv")

us_camp = camp[camp['campus_id'].str.startswith('US')]
us_e24  = enroll[
    enroll['campus_id'].str.startswith('US') &
    (enroll['academic_year'] == 2024)
]

total    = len(us_camp)
reported = us_e24[us_e24['reporting_status'] == 'reported']
missing  = us_e24[us_e24['reporting_status'] == 'missing']

print("=== 2024 US Enrollment Coverage ===")
print(f"Total US campuses:            {total}")
print(f"Campuses with reported data:  {len(reported)}")
print(f"Campuses with MISSING data:   {len(missing)}")
print(f"Coverage rate:                {len(reported)/total*100:.1f}%")

print(f"\n--- Missing campuses by state ---")
missing_detail = missing.merge(us_camp, on='campus_id')
print(missing_detail['region'].value_counts().to_string())

print(f"\n--- Missing campuses by city ---")
print(missing_detail['city'].value_counts().to_string())

print(f"\n--- QA Fixture: US City Coverage ---")
us_qa = qa[qa['country'] == 'US'].copy()
us_qa['gap'] = us_qa['campus_count'] - us_qa['campuses_reporting']
us_qa['coverage_pct'] = (us_qa['campuses_reporting'] / us_qa['campus_count'] * 100).round(1)
print(us_qa[['region','city','campus_count','campuses_reporting',
             'gap','coverage_pct','observed_headcount']].to_string(index=False))

missing_detail.to_csv("../output/us_missing_2024_headcount.csv", index=False)
print(f"\nSaved: output/us_missing_2024_headcount.csv ({len(missing_detail)} rows)")
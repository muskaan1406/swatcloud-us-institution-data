import pandas as pd

inst   = pd.read_csv("../raw_data/institutions.csv")
camp   = pd.read_csv("../raw_data/campuses.csv")
enroll = pd.read_csv("../raw_data/campus_enrollment.csv")
qa     = pd.read_csv("../raw_data/expected_2024_city_rollups.csv")

camp_full = camp.merge(inst[['institution_id','country']], on='institution_id')
enroll_24 = enroll[enroll['academic_year'] == 2024]
camp_e    = camp_full.merge(enroll_24, on='campus_id', how='left')

rollup = (
    camp_e.groupby(['country','region','city'])
    .agg(
        institution_count  = ('institution_id', 'nunique'),
        campus_count       = ('campus_id', 'nunique'),
        campuses_reporting = ('reporting_status', lambda x: (x == 'reported').sum()),
        observed_headcount = ('headcount', 'sum')
    )
    .reset_index()
)
rollup['observed_headcount'] = rollup['observed_headcount'].astype('Int64')

us_qa = qa[qa['country']=='US'].set_index(['region','city'])
us_my = rollup[rollup['country']=='US'].set_index(['region','city'])

cols = ['institution_count','campus_count','campuses_reporting','observed_headcount']
compare = us_qa[cols].join(us_my[cols], lsuffix='_qa', rsuffix='_mine')

print("=== QA Comparison: Your Counts vs Fixture ===")
print(compare.to_string())
print("")
print("=== Mismatch Report ===")

all_ok = True
for col in cols:
    qa_col   = col + '_qa'
    mine_col = col + '_mine'
    mismatch = compare[compare[qa_col] != compare[mine_col]]
    if len(mismatch) > 0:
        all_ok = False
        print("MISMATCH in " + col)
        print(mismatch[[qa_col, mine_col]].to_string())
    else:
        print("OK: " + col + " all 12 cities match")

if all_ok:
    print("")
    print("ALL COUNTS MATCH. Week 1 validation PASSED.")

rollup.to_csv("../output/us_city_rollup_my_counts.csv", index=False)
print("Saved: output/us_city_rollup_my_counts.csv")
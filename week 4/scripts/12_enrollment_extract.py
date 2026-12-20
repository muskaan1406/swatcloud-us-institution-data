import os
import pandas as pd

os.makedirs("../extract", exist_ok=True)

inst = pd.read_csv("../clean/cln_us_institutions.csv")
camp = pd.read_csv("../clean/cln_us_campuses.csv")
enr = pd.read_csv("../staging/stg_us_campus_enrollment.csv")

results = []


def check(name, passed, detail):
    if passed:
        status = "PASS"
    else:
        status = "FAIL"
    results.append({"check": name, "status": status, "detail": detail})
    print(status + " | " + name + " | " + detail)


print("=== Week 4 Enrollment Extract and Reconciliation ===")
print("Enrollment columns: " + ", ".join(enr.columns))
print("")

ext = enr.merge(camp[["campus_id", "institution_id", "city", "region"]], on="campus_id", how="left", validate="many_to_one")
ext = ext.merge(inst[["institution_id", "institution_name", "institution_type"]], on="institution_id", how="left")

check("Extract rows equal staging enrollment rows", len(ext) == len(enr), str(len(ext)) + " vs " + str(len(enr)))
missing_link = int(ext[["institution_id", "city", "region", "institution_type"]].isna().any(axis=1).sum())
check("Extract rows with no institution, city, region or type", missing_link == 0, str(missing_link) + " rows")
dup = int(ext.duplicated(subset=["campus_id", "reporting_year"]).sum())
check("Duplicate campus + year rows", dup == 0, str(dup) + " rows")
years_per = ext.groupby("campus_id")["reporting_year"].nunique()
check("Campuses with all 3 reporting years", int((years_per != 3).sum()) == 0, str(int((years_per != 3).sum())) + " incomplete")

tot = ext.groupby("reporting_year")["headcount"].sum()
by_state = ext.groupby(["reporting_year", "region"])["headcount"].sum().groupby(level=0).sum()
by_city = ext.groupby(["reporting_year", "region", "city"])["headcount"].sum().groupby(level=0).sum()
by_inst = ext.groupby(["reporting_year", "institution_id"])["headcount"].sum().groupby(level=0).sum()
same = bool((tot == by_state).all() and (tot == by_city).all() and (tot == by_inst).all())
check("Year totals agree by state, city and institution", same, "totals: " + ", ".join(str(int(v)) for v in tot.values))

prior = pd.read_csv("../staging/us_enrollment_year_summary.csv")
prior_vals = [int(v) for v in prior["observed_headcount_reported_only"].values]
mine_vals = [int(v) for v in tot.values]
check("Year totals match Week 2 import summary", prior_vals == mine_vals, "Week 2: " + ", ".join(str(v) for v in prior_vals))

qa = pd.read_csv("../raw_data/expected_2024_city_rollups.csv")
qa = qa[qa["country"] == "US"].set_index(["region", "city"])
e24 = ext[ext["reporting_year"] == 2024]
mine = e24.groupby(["region", "city"]).agg(
    institution_count=("institution_id", "nunique"),
    campus_count=("campus_id", "nunique"),
    campuses_reporting=("reporting_status", lambda x: (x == "reported").sum()),
    observed_headcount=("headcount", "sum")
)
cols = ["institution_count", "campus_count", "campuses_reporting", "observed_headcount"]
cmp = qa[cols].join(mine[cols], lsuffix="_qa", rsuffix="_mine")
for col in cols:
    bad = int((cmp[col + "_qa"] != cmp[col + "_mine"]).sum())
    check("2024 fixture " + col + " (" + str(len(cmp)) + " cities)", bad == 0, str(bad) + " mismatches")

ext.to_csv("../extract/us_enrollment_extract.csv", index=False)
report = pd.DataFrame(results)
report.to_csv("../extract/reconciliation_report.csv", index=False)

fails = int((report["status"] == "FAIL").sum())
print("")
if fails == 0:
    print("ALL RECONCILIATION CHECKS PASSED.")
else:
    print(str(fails) + " CHECK(S) FAILED - review above.")
print("Saved: extract/us_enrollment_extract.csv and extract/reconciliation_report.csv")
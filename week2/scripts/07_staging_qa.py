import pandas as pd

inst = pd.read_csv("../staging/stg_us_institutions.csv")
camp = pd.read_csv("../staging/stg_us_campuses.csv")
enr = pd.read_csv("../staging/stg_us_campus_enrollment.csv")

results = []


def check(name, passed, detail):
    if passed:
        status = "PASS"
    else:
        status = "FAIL"
    results.append({"check": name, "status": status, "detail": detail})
    print(status + " | " + name + " | " + detail)


print("=== Week 2 Staging QA ===")

check("Institutions: unique source_id", inst["source_id"].is_unique, str(len(inst)) + " rows")
check("Campuses: unique source_id", camp["source_id"].is_unique, str(len(camp)) + " rows")
check("Enrollment: unique source_id (campus + year)", enr["source_id"].is_unique, str(len(enr)) + " rows")

orphan_camp = int((~camp["institution_id"].isin(inst["institution_id"])).sum())
check("Campuses with no matching institution", orphan_camp == 0, str(orphan_camp) + " orphans")

orphan_enr = int((~enr["campus_id"].isin(camp["campus_id"])).sum())
check("Enrollment rows with no matching campus", orphan_enr == 0, str(orphan_enr) + " orphans")

no_enr = int((~camp["campus_id"].isin(enr["campus_id"])).sum())
check("Campuses with no enrollment rows", no_enr == 0, str(no_enr) + " campuses")

years_per = enr.groupby("campus_id")["reporting_year"].nunique()
incomplete = int((years_per != 3).sum())
check("Campuses with all 3 reporting years", incomplete == 0, str(incomplete) + " campuses incomplete")

null_year = int(enr["reporting_year"].isna().sum())
check("Enrollment rows missing reporting_year", null_year == 0, str(null_year) + " rows")

rep = enr["reporting_status"] == "reported"
rep_no_hc = int((rep & enr["headcount"].isna()).sum())
check("Reported rows with no headcount", rep_no_hc == 0, str(rep_no_hc) + " rows")

notrep_hc = int(((~rep) & enr["headcount"].notna()).sum())
check("Not-reported rows that still have headcount", notrep_hc == 0, str(notrep_hc) + " rows")

rep_2024 = int((rep & (enr["reporting_year"] == 2024)).sum())
check("2024 reported campuses match Week 1 (361)", rep_2024 == 361, str(rep_2024) + " reported")

print("")
print("Reported campuses by year:")
print(enr[rep].groupby("reporting_year").size().to_string())

report = pd.DataFrame(results)
report.to_csv("../staging/staging_qa_report.csv", index=False)

fails = int((report["status"] == "FAIL").sum())
print("")
if fails == 0:
    print("ALL CHECKS PASSED.")
else:
    print(str(fails) + " CHECK(S) FAILED - review above.")
print("Saved: staging/staging_qa_report.csv")
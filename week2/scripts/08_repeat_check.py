import hashlib
import os
import pandas as pd
from datetime import datetime

stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

files = {
    "stg_us_institutions": "../staging/stg_us_institutions.csv",
    "stg_us_campuses": "../staging/stg_us_campuses.csv",
    "stg_us_campus_enrollment": "../staging/stg_us_campus_enrollment.csv"
}


def fingerprint(path):
    df = pd.read_csv(path)
    df = df.drop(columns=["import_batch", "imported_at"])
    text = df.to_csv(index=False)
    return hashlib.md5(text.encode("utf-8")).hexdigest()


rows = []
for name in files:
    rows.append({"run_at": stamp, "table_name": name, "fingerprint": fingerprint(files[name])})
new = pd.DataFrame(rows)

log_path = "../staging/repeat_check.csv"
print("=== Week 2 Repeatability Check ===")
if os.path.exists(log_path):
    old = pd.read_csv(log_path)
    last = old.groupby("table_name").tail(1).set_index("table_name")
    for i in range(len(new)):
        name = new.loc[i, "table_name"]
        if last.loc[name, "fingerprint"] == new.loc[i, "fingerprint"]:
            print("MATCH     | " + name + " | same data as previous run")
        else:
            print("DIFFERENT | " + name + " | data changed since previous run")
    combined = pd.concat([old, new])
else:
    print("First fingerprint saved. Run 06_ingest_staging.py again, then run this script again to compare.")
    combined = new
combined.to_csv(log_path, index=False)

enr = pd.read_csv("../staging/stg_us_campus_enrollment.csv")
enr["is_reported"] = enr["reporting_status"] == "reported"
summary = enr.groupby("reporting_year").agg(
    rows_loaded=("source_id", "count"),
    campuses_reported=("is_reported", "sum"),
    observed_headcount_reported_only=("headcount", "sum")
).reset_index()
summary["campuses_missing"] = summary["rows_loaded"] - summary["campuses_reported"]
summary["coverage_pct"] = (100 * summary["campuses_reported"] / summary["rows_loaded"]).round(1)
summary["observed_headcount_reported_only"] = summary["observed_headcount_reported_only"].astype("int64")
summary.to_csv("../staging/us_enrollment_year_summary.csv", index=False)

print("")
print("Import summary by reporting year (headcount = reported campuses only, partial):")
print(summary.to_string(index=False))
print("")
print("Saved: staging/repeat_check.csv and staging/us_enrollment_year_summary.csv")
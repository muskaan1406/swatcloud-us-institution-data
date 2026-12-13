import os
import pandas as pd
from datetime import datetime

stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
batch = "WK2-" + datetime.now().strftime("%Y%m%d-%H%M%S")

os.makedirs("../staging", exist_ok=True)

inst = pd.read_csv("../raw_data/institutions.csv")
camp = pd.read_csv("../raw_data/campuses.csv")
enroll = pd.read_csv("../raw_data/campus_enrollment.csv")

us_inst = inst[inst["country"] == "US"].copy()
us_camp = camp[camp["campus_id"].str.startswith("US")].copy()
us_enr = enroll[enroll["campus_id"].str.startswith("US")].copy()

us_enr["reporting_year"] = us_enr["academic_year"]


def add_meta(df, file_name, key_cols):
    df["source_system"] = "SWATCLOUD_STARTER"
    df["source_file"] = file_name
    df["source_row"] = range(2, len(df) + 2)
    df["source_id"] = df[key_cols].astype(str).agg("-".join, axis=1)
    df["import_batch"] = batch
    df["imported_at"] = stamp
    return df


us_inst = add_meta(us_inst, "institutions.csv", ["institution_id"])
us_camp = add_meta(us_camp, "campuses.csv", ["campus_id"])
us_enr = add_meta(us_enr, "campus_enrollment.csv", ["campus_id", "academic_year"])

us_inst.to_csv("../staging/stg_us_institutions.csv", index=False)
us_camp.to_csv("../staging/stg_us_campuses.csv", index=False)
us_enr.to_csv("../staging/stg_us_campus_enrollment.csv", index=False)

years = sorted(us_enr["reporting_year"].unique())
year_text = ",".join(str(y) for y in years)

log = pd.DataFrame({
    "table_name": ["stg_us_institutions", "stg_us_campuses", "stg_us_campus_enrollment"],
    "source_file": ["institutions.csv", "campuses.csv", "campus_enrollment.csv"],
    "rows_in_file": [len(inst), len(camp), len(enroll)],
    "us_rows_loaded": [len(us_inst), len(us_camp), len(us_enr)],
    "distinct_source_ids": [us_inst["source_id"].nunique(), us_camp["source_id"].nunique(), us_enr["source_id"].nunique()],
    "reporting_years": ["n/a", "n/a", year_text],
    "import_batch": batch,
    "imported_at": stamp
})
log.to_csv("../staging/import_log.csv", index=False)

print("=== Week 2 Staging Import ===")
print("Batch: " + batch)
print(log[["table_name", "rows_in_file", "us_rows_loaded", "distinct_source_ids", "reporting_years"]].to_string(index=False))
print("")
print("Saved 3 staging tables + import_log.csv in the staging folder")
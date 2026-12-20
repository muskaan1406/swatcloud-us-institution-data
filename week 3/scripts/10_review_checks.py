import pandas as pd

inst = pd.read_csv("../clean/cln_us_institutions.csv")
camp = pd.read_csv("../clean/cln_us_campuses.csv")
enr = pd.read_csv("../staging/stg_us_campus_enrollment.csv")

print("=== Week 3 Review Checks ===")
print("")
print("split_group values in institutions:")
print(inst["split_group"].value_counts(dropna=False).to_string())

# Part A: campuses sharing institution + city + region
key = ["institution_id", "city", "region"]
shared = camp[camp.duplicated(subset=key, keep=False)].copy()
groups = shared.groupby(key).size()
print("")
print("Part A: campuses sharing institution + city + region")
print("Rows in shared groups: " + str(len(shared)))
print("Distinct groups: " + str(len(groups)))
print("Group sizes (campuses per group):")
print(groups.value_counts().sort_index().to_string())

wide = enr.pivot(index="campus_id", columns="academic_year", values="headcount")
all_missing = wide.isna().all(axis=1)
sig = wide.fillna(-1).astype(int).astype(str).agg("|".join, axis=1)
shared["pattern"] = shared["campus_id"].map(sig)
shared["has_data"] = (~shared["campus_id"].map(all_missing)).astype(bool)

res = shared.groupby(key).agg(
    campuses=("campus_id", "count"),
    distinct_patterns=("pattern", "nunique"),
    any_data=("has_data", "max")
).reset_index()
identical = res[(res["distinct_patterns"] == 1) & (res["any_data"])]
print("")
print("Groups with identical 2023-2025 headcounts (possible duplicates): " + str(len(identical)))
print("Groups with different headcounts (valid separate campuses): " + str(len(res) - len(identical)))

shared.to_csv("../clean/shared_city_campuses_review.csv", index=False)
identical.to_csv("../clean/possible_duplicate_campuses.csv", index=False)

# Part B: primary city and region match a campus location
pc = inst[["institution_id", "primary_city", "primary_region"]].merge(
    camp[["institution_id", "city", "region"]], on="institution_id")
pc["match"] = (pc["primary_city"] == pc["city"]) & (pc["primary_region"] == pc["region"])
ok = pc.groupby("institution_id")["match"].max()
bad_ids = ok[~ok].index
print("")
print("Part B: institutions whose primary city/region matches none of their campuses: " + str(len(bad_ids)))
if len(bad_ids) > 0:
    bad = inst[inst["institution_id"].isin(bad_ids)]
    print(bad[["institution_id", "primary_city", "primary_region"]].head(5).to_string(index=False))
    bad.to_csv("../clean/primary_location_mismatch.csv", index=False)

print("")
print("Saved review files in the clean folder")
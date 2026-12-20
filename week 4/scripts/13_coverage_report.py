import pandas as pd

ext = pd.read_csv("../extract/us_enrollment_extract.csv")
ext["is_reported"] = ext["reporting_status"] == "reported"


def build(keys):
    g = ext.groupby(keys + ["reporting_year"]).agg(
        institutions=("institution_id", "nunique"),
        campuses=("campus_id", "nunique"),
        campuses_reporting=("is_reported", "sum"),
        observed_headcount=("headcount", "sum")
    ).reset_index()
    g["campuses_missing"] = g["campuses"] - g["campuses_reporting"]
    g["coverage_pct"] = (100 * g["campuses_reporting"] / g["campuses"]).round(1)
    g["observed_headcount"] = g["observed_headcount"].astype("int64")
    g["total_status"] = g["campuses_missing"].apply(
        lambda m: "complete" if m == 0 else "partial: " + str(int(m)) + " campus(es) missing")
    return g


state = build(["region"])
city = build(["region", "city"])

state.to_csv("../extract/state_coverage_report.csv", index=False)
city.to_csv("../extract/city_coverage_report.csv", index=False)

trend = city.pivot_table(index=["region", "city"], columns="reporting_year", values="coverage_pct").reset_index()
trend.to_csv("../extract/city_coverage_trend.csv", index=False)

print("=== Week 4 State and City Coverage Report ===")
print("")
print("State coverage, 2024 (headcount = reported campuses only, partial where campuses are missing):")
s24 = state[state["reporting_year"] == 2024].sort_values("coverage_pct")
print(s24[["region", "campuses", "campuses_reporting", "campuses_missing", "coverage_pct", "observed_headcount", "total_status"]].to_string(index=False))
print("")
print("Five lowest-coverage cities, 2024:")
c24 = city[city["reporting_year"] == 2024].sort_values("coverage_pct").head(5)
print(c24[["region", "city", "campuses", "campuses_missing", "coverage_pct", "observed_headcount"]].to_string(index=False))
print("")
print("City coverage trend (coverage_pct by year):")
print(trend.to_string(index=False))

print("")
print("=== Reconciliation ===")
year_camp = ext.groupby("reporting_year")["campus_id"].nunique()
year_head = ext.groupby("reporting_year")["headcount"].sum()
for name, g in [("state", state), ("city", city)]:
    c_ok = bool((g.groupby("reporting_year")["campuses"].sum() == year_camp).all())
    h_ok = bool((g.groupby("reporting_year")["observed_headcount"].sum() == year_head).all())
    if c_ok and h_ok:
        print("PASS | " + name + " report campuses and headcount add up to the yearly totals")
    else:
        print("FAIL | " + name + " report does not add up to the yearly totals")
print("")
print("Saved: state_coverage_report.csv, city_coverage_report.csv, city_coverage_trend.csv in the extract folder")
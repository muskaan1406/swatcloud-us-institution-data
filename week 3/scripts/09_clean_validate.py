import os
import pandas as pd
from datetime import datetime

os.makedirs("../clean", exist_ok=True)
stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

inst = pd.read_csv("../staging/stg_us_institutions.csv")
camp = pd.read_csv("../staging/stg_us_campuses.csv")

meta = ["source_system", "source_file", "source_id", "source_row", "import_batch", "imported_at"]
report = []
flagged = []

print("=== Week 3 Cleaning and Validation ===")
print("Institution columns: " + ", ".join(inst.columns))
print("Campus columns: " + ", ".join(camp.columns))
print("")


def log(check, count, action):
    report.append({"check": check, "rows_affected": int(count), "action": action})
    print(str(int(count)).rjust(5) + " | " + check + " | " + action)


def blank(s):
    m = s.isna() | (s.astype("string").str.strip() == "")
    return m.fillna(True).astype(bool)


def flag(df, mask, label, id_col):
    sub = df[mask].copy()
    sub["issue"] = label
    flagged.append(sub[[id_col, "source_id", "issue"]])


# Step 1: trim spaces and collapse double spaces in text columns
for name, df in [("institutions", inst), ("campuses", camp)]:
    for c in df.columns:
        if c in meta:
            continue
        if df[c].dtype == "object" or pd.api.types.is_string_dtype(df[c]):
            before = df[c].astype("string")
            df[c] = before.str.strip().str.replace(r"\s+", " ", regex=True)
            changed = int((before.fillna("") != df[c].fillna("")).sum())
            if changed > 0:
                log("extra spaces in " + name + "." + c, changed, "trimmed")

# Step 2: standardize type and region formatting
type_cols = [c for c in inst.columns if "type" in c.lower() and c not in meta]
type_col = type_cols[0] if len(type_cols) > 0 else None
if type_col is not None:
    inst[type_col] = inst[type_col].astype("string").str.lower()
two = (camp["region"].astype("string").str.len() == 2).fillna(False)
camp.loc[two, "region"] = camp.loc[two, "region"].str.upper()

# Step 3: missing values
for c in ["institution_id", "institution_name", type_col]:
    if c is not None:
        m = blank(inst[c])
        log("institutions with missing " + c, m.sum(), "flagged")
        flag(inst, m, "missing " + c, "institution_id")
for c in ["campus_id", "institution_id", "city", "region"]:
    m = blank(camp[c])
    log("campuses with missing " + c, m.sum(), "flagged")
    flag(camp, m, "missing " + c, "campus_id")

# Step 4: duplicates
d1 = inst["institution_id"].duplicated(keep=False)
log("duplicate institution_id", d1.sum(), "flagged")
flag(inst, d1, "duplicate institution_id", "institution_id")
d2 = inst["institution_name"].duplicated(keep=False)
log("same institution_name on different IDs", d2.sum(), "review")
flag(inst, d2, "duplicate institution_name (review)", "institution_id")
d3 = camp["campus_id"].duplicated(keep=False)
log("duplicate campus_id", d3.sum(), "flagged")
flag(camp, d3, "duplicate campus_id", "campus_id")
d4 = camp.duplicated(subset=["institution_id", "city", "region"], keep=False)
log("campuses sharing institution + city + region", d4.sum(), "review (can be valid)")

# Step 5: institution type check
if type_col is not None:
    valid_types = ["public_college", "private_career_college", "university"]
    bad_type = (~inst[type_col].isin(valid_types)) & (~blank(inst[type_col]))
    log("institutions with unexpected " + type_col, bad_type.sum(), "flagged")
    flag(inst, bad_type, "unexpected type", "institution_id")
else:
    print("No type column found in institutions - check column list above")

# Step 6: geography checks
codes = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
names = "Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|District of Columbia|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|West Virginia|Wisconsin|Wyoming".split("|")
valid_regions = codes + names
bad_region = (~camp["region"].isin(valid_regions)) & (~blank(camp["region"]))
log("campuses with region not a U.S. state", bad_region.sum(), "flagged")
flag(camp, bad_region, "invalid region", "campus_id")
if bad_region.sum() > 0:
    print("      invalid regions: " + ",".join(str(v) for v in sorted(camp.loc[bad_region, "region"].unique())[:10]))

raw_city = camp["city"].dropna()
variants = raw_city.nunique() - raw_city.str.lower().nunique()
log("city names differing only by upper/lower case", variants, "review")

orphans = (~camp["institution_id"].isin(inst["institution_id"]))
log("campuses with no matching institution", orphans.sum(), "flagged")
flag(camp, orphans, "no matching institution", "campus_id")
no_campus = (~inst["institution_id"].isin(camp["institution_id"]))
log("institutions with no campus", no_campus.sum(), "flagged")
flag(inst, no_campus, "no campus", "institution_id")

# Save outputs
inst["cleaned_at"] = stamp
camp["cleaned_at"] = stamp
inst.to_csv("../clean/cln_us_institutions.csv", index=False)
camp.to_csv("../clean/cln_us_campuses.csv", index=False)
pd.DataFrame(report).to_csv("../clean/cleaning_report.csv", index=False)
if len(flagged) > 0:
    all_flags = pd.concat(flagged)
else:
    all_flags = pd.DataFrame(columns=["id", "source_id", "issue"])
all_flags.to_csv("../clean/flagged_records.csv", index=False)

print("")
print("Clean institutions: " + str(len(inst)) + " | Clean campuses: " + str(len(camp)))
print("Flagged rows: " + str(len(all_flags)))
print("Saved 4 files in the clean folder")
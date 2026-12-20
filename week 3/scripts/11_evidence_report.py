import os
import pandas as pd

NL = chr(10)

inst = pd.read_csv("../clean/cln_us_institutions.csv")
camp = pd.read_csv("../clean/cln_us_campuses.csv")
report = pd.read_csv("../clean/cleaning_report.csv")
flags = pd.read_csv("../clean/flagged_records.csv")
shared = pd.read_csv("../clean/shared_city_campuses_review.csv")
dups = pd.read_csv("../clean/possible_duplicate_campuses.csv")

mism = 0
if os.path.exists("../clean/primary_location_mismatch.csv"):
    mism = len(pd.read_csv("../clean/primary_location_mismatch.csv"))
groups = shared.groupby(["institution_id", "city", "region"]).ngroups

summary = pd.DataFrame({
    "Metric": [
        "Clean institutions",
        "Clean campuses",
        "Flagged records",
        "Campus groups sharing institution + city + region",
        "Of those, groups with identical 2023-2025 headcounts (possible duplicates)",
        "Institutions whose primary city/region matches none of their campuses"
    ],
    "Value": [len(inst), len(camp), len(flags), groups, len(dups), mism]
})

findings = pd.DataFrame({
    "#": [1, 2, 3, 4, 5, 6],
    "Finding": [
        "92 campus rows share institution, city and region (44 groups: 40 pairs, 4 triples)",
        "Extra spaces and upper/lower case differences in text fields",
        "Institution type values",
        "Campus regions and primary location",
        "Duplicate and orphan records",
        "split_group field (train 180, validation 40, test 40, score 40)"
    ],
    "Result": [
        "No group has identical headcounts; all 44 differ",
        "0 rows changed",
        "0 unexpected or missing types",
        "0 invalid regions; 0 primary location mismatches",
        "0 duplicate IDs; 0 orphan campuses; 0 institutions without a campus",
        "Present in all 300 institutions"
    ],
    "Decision": [
        "Valid separate campuses; all 401 kept",
        "No change needed",
        "No change needed",
        "No change needed",
        "No change needed",
        "Kept unchanged, not used in cleaning; purpose to confirm with supervisor"
    ]
})

sections = [
    ("Summary", summary, ""),
    ("Cleaning and validation checks (Script 09)", report, ""),
    ("Flagged records", flags, "No flagged records: 0 rows."),
    ("Possible duplicate campuses (Script 10)", dups, "None: no group of same-city campuses has identical 2023 to 2025 headcounts."),
    ("Findings and decisions (fix log)", findings, "")
]


def md_table(df):
    df = df.fillna("")
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |"]
    lines.append("| " + " | ".join("---" for c in cols) + " |")
    for i in range(len(df)):
        lines.append("| " + " | ".join(str(v) for v in df.iloc[i].tolist()) + " |")
    return NL.join(lines)


css = "<style>"
css += "body{font-family:Arial,sans-serif;max-width:1000px;margin:30px auto;padding:0 20px;}"
css += "h1{color:#0F1F38;border-bottom:3px solid #2E9BDA;padding-bottom:8px;}"
css += "h2{color:#1E3A5F;margin-top:32px;}"
css += "table{border-collapse:collapse;width:100%;font-size:13px;}"
css += "th{background:#0F1F38;color:#fff;text-align:left;padding:8px;}"
css += "td{border:1px solid #ccc;padding:8px;}"
css += "</style>"
intro = "Swatcloud Internship | Data Analytics with AI | Herzing College Toronto"
goal = "Deliverable: Clean U.S. institution and campus records with type and geography checks"

html = "<!DOCTYPE html><html><head><meta charset='utf-8'><title>Week 3 Evidence Report</title>" + css + "</head><body>"
html += "<h1>Week 3 Evidence: Cleaning Checks and Fix Log</h1><p>" + intro + "<br>" + goal + "</p>"
md = "# Week 3 Evidence: Cleaning Checks and Fix Log" + NL + NL + intro + NL + goal + NL + NL

for title, df, note in sections:
    html += "<h2>" + title + "</h2>"
    md += "## " + title + NL + NL
    if len(df) == 0:
        html += "<p>" + note + "</p>"
        md += note + NL + NL
    else:
        html += df.to_html(index=False, border=0)
        md += md_table(df) + NL + NL

html += "</body></html>"

with open("../clean/week3_evidence_report.html", "w", encoding="utf-8") as f:
    f.write(html)
with open("../clean/week3_evidence_report.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Saved: clean/week3_evidence_report.html and clean/week3_evidence_report.md")
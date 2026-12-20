import pandas as pd

NL = chr(10)

recon = pd.read_csv("../extract/reconciliation_report.csv")
state = pd.read_csv("../extract/state_coverage_report.csv")
trend = pd.read_csv("../extract/city_coverage_trend.csv")
ext = pd.read_csv("../extract/us_enrollment_extract.csv")

passed = int((recon["status"] == "PASS").sum())
summary = pd.DataFrame({
    "Metric": [
        "Enrollment extract rows",
        "Campuses in extract",
        "Reporting years",
        "Reconciliation checks passed",
        "Reconciliation checks failed"
    ],
    "Value": [
        len(ext),
        ext["campus_id"].nunique(),
        ", ".join(str(y) for y in sorted(ext["reporting_year"].unique())),
        passed,
        len(recon) - passed
    ]
})

findings = pd.DataFrame({
    "#": [1, 2, 3, 4, 5],
    "Finding": [
        "One headcount column, no fall vs 12-month split",
        "Year totals across state, city and institution",
        "2024 city counts vs expected fixture",
        "Every state is partial in 2024 (40 campuses missing)",
        "Coverage swings between years"
    ],
    "Result": [
        "Single headcount column",
        "All levels agree and match Week 2 summary",
        "0 mismatches on 4 metrics for 12 cities",
        "CA 87.0%, WA 87.0%, IL 89.9%, TX 91.8%, NY 92.2%, MA 94.1%",
        "Los Angeles 100.0 then 88.9; Chicago 92.9, 83.3, 95.2"
    ],
    "Decision": [
        "Labelled as headcount; nothing substituted",
        "No change needed",
        "No change needed",
        "Headcount labelled as reported campuses only (partial)",
        "Kept as findings for the Week 5 rerun"
    ]
})

sections = [
    ("Summary", summary),
    ("Reconciliation checks (Script 12)", recon),
    ("State coverage by year (Script 13)", state),
    ("City coverage trend, coverage % by year (Script 13)", trend),
    ("Findings and decisions (fix log)", findings)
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
css += "body{font-family:Arial,sans-serif;max-width:1000px;"
css += "margin:30px auto;padding:0 20px;}"
css += "h1{color:#0F1F38;border-bottom:3px solid #2E9BDA;padding-bottom:8px;}"
css += "h2{color:#1E3A5F;margin-top:32px;}"
css += "table{border-collapse:collapse;width:100%;font-size:13px;}"
css += "th{background:#0F1F38;color:#fff;text-align:left;padding:8px;}"
css += "td{border:1px solid #ccc;padding:8px;}"
css += "</style>"

intro = "Swatcloud Internship | Data Analytics with AI | Herzing College Toronto"
goal = "Deliverable: Reconciled U.S. enrollment extract and state/city coverage report"
note = "Headcount is for reported campuses only and is partial where campuses are missing."

html = "<!DOCTYPE html><html><head><meta charset='utf-8'>"
html += "<title>Week 4 Evidence Report</title>" + css + "</head><body>"
html += "<h1>Week 4 Evidence: Reconciliation and Coverage</h1>"
html += "<p>" + intro + "<br>" + goal + "<br>" + note + "</p>"
md = "# Week 4 Evidence: Reconciliation and Coverage" + NL + NL
md += intro + NL + goal + NL + note + NL + NL

for title, df in sections:
    html += "<h2>" + title + "</h2>" + df.to_html(index=False, border=0)
    md += "## " + title + NL + NL + md_table(df) + NL + NL

html += "</body></html>"

with open("../extract/week4_evidence_report.html", "w", encoding="utf-8") as f:
    f.write(html)
with open("../extract/week4_evidence_report.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Saved: extract/week4_evidence_report.html and .md")
import pandas as pd

files = [
    ("Import log (row counts, source IDs, reporting years)", "../staging/import_log.csv"),
    ("Staging QA results (11 checks)", "../staging/staging_qa_report.csv"),
    ("Import summary by reporting year (headcount = reported campuses only, partial)", "../staging/us_enrollment_year_summary.csv"),
    ("Repeatability check (data fingerprints across runs)", "../staging/repeat_check.csv")
]

fix_log = pd.DataFrame({
    "#": [1, 2, 3],
    "Issue": [
        "Script printed nothing when run as .\\06_ingest_staging.py",
        "Script missing from the Week 2 scripts folder",
        "Script needs ..\\raw_data, which Week 2 did not have"
    ],
    "Cause": [
        "Run without python, so it never executed",
        "Saved in the Week 1 scripts folder by mistake",
        "Raw files only existed in the Week 1 folder"
    ],
    "Fix": [
        "Ran python 06_ingest_staging.py",
        "Moved the file with Move-Item",
        "Copied raw_data into swatcloud_week2"
    ]
})

css = "<style>body{font-family:Arial,sans-serif;max-width:1000px;margin:30px auto;padding:0 20px;color:#1a1a1a}h1{color:#0F1F38;border-bottom:3px solid #2E9BDA;padding-bottom:8px}h2{color:#1E3A5F;margin-top:32px}table{border-collapse:collapse;width:100%;font-size:13px}th{background:#0F1F38;color:#fff;text-align:left;padding:8px}td{border:1px solid #ccc;padding:8px;word-break:break-all}tr:nth-child(even) td{background:#F4F7FB}</style>"

html = "<!DOCTYPE html><html><head><meta charset='utf-8'><title>Week 2 Evidence Report</title>" + css + "</head><body>"
html += "<h1>Week 2 Evidence: Import Log, QA Results and Fix Log</h1>"
html += "<p>Swatcloud Internship | Data Analytics with AI | Herzing College Toronto<br>Deliverable: Repeatable U.S. staging tables with source IDs and reporting years</p>"
html += "<h2>Fix log</h2>" + fix_log.to_html(index=False, border=0)

for title, path in files:
    df = pd.read_csv(path)
    html += "<h2>" + title + "</h2>" + df.to_html(index=False, border=0)

html += "</body></html>"

with open("../staging/week2_evidence_report.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Saved: staging/week2_evidence_report.html")
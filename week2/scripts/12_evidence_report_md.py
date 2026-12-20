import pandas as pd

NL = chr(10)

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


def md_table(df):
    df = df.fillna("")
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |"]
    lines.append("| " + " | ".join("---" for c in cols) + " |")
    for i in range(len(df)):
        lines.append("| " + " | ".join(str(v) for v in df.iloc[i].tolist()) + " |")
    return NL.join(lines)


text = "# Week 2 Evidence: Import Log, QA Results and Fix Log" + NL + NL
text += "Swatcloud Internship | Data Analytics with AI | Herzing College Toronto" + NL
text += "Deliverable: Repeatable U.S. staging tables with source IDs and reporting years" + NL + NL
text += "## Fix log" + NL + NL + md_table(fix_log) + NL + NL

for title, path in files:
    df = pd.read_csv(path)
    text += "## " + title + NL + NL + md_table(df) + NL + NL

with open("../staging/week2_evidence_report.md", "w", encoding="utf-8") as f:
    f.write(text)

print("Saved: staging/week2_evidence_report.md")
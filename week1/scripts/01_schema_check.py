import pandas as pd

files = {
    "institutions":      "../raw_data/institutions.csv",
    "campuses":          "../raw_data/campuses.csv",
    "campus_enrollment": "../raw_data/campus_enrollment.csv",
    "programs":          "../raw_data/programs.csv",
}

for name, path in files.items():
    df = pd.read_csv(path, nrows=5)
    print(f"\n{'='*55}")
    print(f"FILE: {name}.csv")
    print(f"Columns: {list(df.columns)}")
    print(df.head(3).to_string())
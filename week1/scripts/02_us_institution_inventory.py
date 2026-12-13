import pandas as pd

inst = pd.read_csv("../raw_data/institutions.csv")
us = inst[inst['country'] == 'US'].copy()

print(f"Total US institutions: {len(us)}")

print(f"\n--- By institution_type ---")
print(us['institution_type'].value_counts().to_string())

print(f"\n--- By primary_region (state) ---")
print(us['primary_region'].value_counts().to_string())

print(f"\n--- By primary_city ---")
print(us['primary_city'].value_counts().to_string())

print(f"\n--- Null check ---")
print(us.isnull().sum().to_string())

out = us.groupby(['institution_type','primary_region','primary_city']).size() \
        .reset_index(name='institution_count')
out.to_csv("../output/us_institution_type_inventory.csv", index=False)
print(f"\nSaved: output/us_institution_type_inventory.csv ({len(out)} rows)")
import pandas as pd

inst = pd.read_csv("../raw_data/institutions.csv")
camp = pd.read_csv("../raw_data/campuses.csv")

us_inst = inst[inst['country'] == 'US']
us_camp = camp[camp['campus_id'].str.startswith('US')]

print(f"Total US institutions:                   {len(us_inst)}")
print(f"Total US campuses:                       {len(us_camp)}")
print(f"Distinct institution_ids in campus file: {us_camp['institution_id'].nunique()}")

print(f"\n--- US campuses per state ---")
print(us_camp['region'].value_counts().to_string())

print(f"\n--- US campuses per city ---")
print(us_camp['city'].value_counts().to_string())

cities_per_inst = us_camp.groupby('institution_id')['city'].nunique() \
                         .reset_index(name='city_count')
multi_city = cities_per_inst[cities_per_inst['city_count'] > 1]
print(f"\nInstitutions with campuses in >1 city: {len(multi_city)}")

sample_id = multi_city['institution_id'].iloc[0]
sample = us_camp[us_camp['institution_id'] == sample_id]
print(f"\nExample multi-city institution ({sample_id}):")
print(sample.to_string(index=False))

print(f"\n--- Why campus rows must NOT be used to count institutions ---")
print(f"  campus rows:                 {len(us_camp)}")
print(f"  DISTINCT institution_ids:    {us_camp['institution_id'].nunique()}")
print(f"  Inflation if not deduplicated: "
      f"{len(us_camp) - us_camp['institution_id'].nunique()} extra rows")

multi_city.merge(us_inst[['institution_id','institution_name']], on='institution_id') \
          .to_csv("../output/us_multicity_institutions.csv", index=False)
print(f"\nSaved: output/us_multicity_institutions.csv")
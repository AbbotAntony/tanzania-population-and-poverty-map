"""Join the data tables to region boundaries and write data/tanzania.js for the web map.

Run from this folder:   pip install geopandas
                        python prepare_data.py
"""
import geopandas as gpd
import pandas as pd

BOUNDARIES = "data/regions.geojson"
TABLES = ["data/population_2022.csv", "data/poverty_by_region.csv"]   # add new CSV files here
OUTPUT = "data/tanzania.js"

regions = gpd.read_file(BOUNDARIES)

# 1. Area in km2, measured in an equal-area projection (never in degrees)
regions["area_km2"] = regions.to_crs("ESRI:102022").area / 1e6

# 2. Join every table. Names must match exactly, or a region would go missing.
#    Leave a cell empty where there is no figure: the map shows it in grey.
for path in TABLES:
    table = pd.read_csv(path)
    only_map = sorted(set(regions["region"]) - set(table["region"]))
    only_csv = sorted(set(table["region"]) - set(regions["region"]))
    if only_map or only_csv:
        raise SystemExit(f"Names do not match in {path}.\n"
                         f"  Only in boundaries: {only_map}\n  Only in CSV: {only_csv}")
    regions = regions.merge(table, on="region", validate="one_to_one")

# Optional: add a land_area_km2 column to the population CSV to use official NBS areas instead
if "land_area_km2" in regions:
    regions["area_km2"] = regions["land_area_km2"].fillna(regions["area_km2"])

# 3. Density
regions["density"] = (regions["population"] / regions["area_km2"]).round(0).astype(int)
regions["area_km2"] = regions["area_km2"].round(0).astype(int)

# 4. Save as a .js file, so the page also opens by double-clicking index.html
with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write("var tanzania = " + regions.to_json(drop_id=True) + ";\n")

print(regions.drop(columns="geometry").to_string(index=False))
print(f"\n{len(regions)} regions, {regions['population'].sum():,} people. Wrote {OUTPUT}")

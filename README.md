# Tanzania population density and poverty map

**Live map:** <https://abbotantony.github.io/tanzania-population-and-poverty-map/>

Interactive map of Tanzania's 31 regions: people per km² (2022 census) and basic needs poverty (Mainland 2017–18, Zanzibar 2019/20). Built with GeoPandas and Leaflet.

## Files

| File | What it does |
|---|---|
| `data/regions.geojson` | Boundaries of the 31 regions |
| `data/population_2022.csv` | Census population by region |
| `data/poverty_by_region.csv` | Basic needs and food poverty rates, with the survey each came from |
| `data/background.js` | Spare background (countries and lakes), used when no CARTO key is set |
| `prepare_data.py` | Joins the tables to the boundaries, calculates density, writes `data/tanzania.js` |
| `index.html` | The map |

## Update the map

1. Edit a CSV in `data/`, or add a new one and list it in `TABLES` in `prepare_data.py`.
   For a new map, also copy one block of `themes` in `index.html`.
2. Run `pip install geopandas`, then `python prepare_data.py`.
3. Open `index.html`.

## Sources

- Population: National Bureau of Statistics, 2022 Population and Housing Census.
- Poverty, Mainland: National Bureau of Statistics, 2017–18 Household Budget Survey Key Indicators Report, Table 4.3.
- Poverty, Zanzibar: Office of the Chief Government Statistician, 2019/20 Household Budget Survey Main Report, Tables 7.3 and 7.4. The report gives districts. Regional rates here are calculated from them, weighting each district by the population implied by its poverty rate and its share of the poor.
- The two surveys use different years and poverty lines (TZS 49,320 and TZS 66,313 per adult equivalent per month), so Mainland and Zanzibar rates are not strictly comparable.
- Boundaries: geoBoundaries (CC BY 4.0). Districts were merged into regions and simplified.
- Area is measured from the boundaries, without the great lakes, so densities can differ from those that NBS publishes, mostly in small regions such as Dar es Salaam.
- Background map: OpenStreetMap contributors, CARTO. It needs a free CARTO API key, set as `cartoKey` in `index.html`. If you copy this project, get your own at <https://carto.com/basemaps/apikey>. With no key, the map uses its own background from Natural Earth (public domain).

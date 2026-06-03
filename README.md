# pycomorosmaps

Python package providing Comoros administrative boundary maps as `geopandas.GeoDataFrame` objects — a Python port of the R package [`comorosmaps`](https://github.com/hhousni/comorosmaps).

## Installation

```bash
pip install pycomorosmaps
```

## Usage

```python
import pycomorosmaps as cm

# National boundary
comoros = cm.comoros()

# Islands
gc = cm.grande_comore()
moh = cm.moheli()
anj = cm.anjouan()

# Administrative levels
prefectures = cm.get_prefectures(island="all")
communes    = cm.get_communes(island="anjouan")
cities      = cm.get_cities(island="grande comore")

# Quick plot
communes.plot()
```

## Requirements

- Python >= 3.9
- geopandas >= 0.12

## Data

Shapefiles sourced from [OCHA](https://data.humdata.org/dataset/cod-ab-com) (adm0–adm3) and OpenStreetMap (cities).

## License

MIT

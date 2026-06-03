"""Internal helpers to load bundled GeoPackage data files."""

import importlib.resources
import geopandas as gpd

_ISLAND_NAMES = {"grande comore", "moheli", "anjouan", "all"}


def _load_layer(gpkg_name: str, island: str = "all") -> gpd.GeoDataFrame:
    """Load a layer from a bundled .gpkg file, optionally filtered by island."""
    island = island.lower()
    if island not in _ISLAND_NAMES:
        raise ValueError(
            f"island must be one of {sorted(_ISLAND_NAMES)}, got {island!r}"
        )

    with importlib.resources.path("pycomorosmaps.data", gpkg_name) as path:
        gdf = gpd.read_file(path)

    if island != "all":
        col = next(
            (c for c in gdf.columns if "island" in c.lower() or "ile" in c.lower()),
            None,
        )
        if col is not None:
            gdf = gdf[gdf[col].str.lower() == island].copy()

    return gdf.reset_index(drop=True)


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------

def comoros() -> gpd.GeoDataFrame:
    """Return the national boundary of the Comoros (adm0)."""
    return _load_layer("comoros_adm0.gpkg")


def grande_comore(island: str = "grande comore") -> gpd.GeoDataFrame:
    """Return the boundary of Grande Comore."""
    return _load_layer("comoros_adm1.gpkg", island="grande comore")


def moheli() -> gpd.GeoDataFrame:
    """Return the boundary of Moheli."""
    return _load_layer("comoros_adm1.gpkg", island="moheli")


def anjouan() -> gpd.GeoDataFrame:
    """Return the boundary of Anjouan."""
    return _load_layer("comoros_adm1.gpkg", island="anjouan")


def get_prefectures(island: str = "all") -> gpd.GeoDataFrame:
    """Return prefectures (adm2). Filter by island name or use 'all'."""
    return _load_layer("comoros_adm2.gpkg", island=island)


def get_communes(island: str = "all") -> gpd.GeoDataFrame:
    """Return communes (adm3). Filter by island name or use 'all'."""
    return _load_layer("comoros_adm3.gpkg", island=island)


def get_cities(island: str = "all") -> gpd.GeoDataFrame:
    """Return cities/localities. Filter by island name or use 'all'."""
    return _load_layer("comoros_cities.gpkg", island=island)

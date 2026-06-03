"""
pycomorosmaps — Comoros administrative boundary maps for Python.

Functions return geopandas.GeoDataFrame objects.
"""

from pycomorosmaps._data import (
    comoros,
    grande_comore,
    moheli,
    anjouan,
    get_communes,
    get_prefectures,
    get_cities,
)

__version__ = "0.1.0"
__all__ = [
    "comoros",
    "grande_comore",
    "moheli",
    "anjouan",
    "get_communes",
    "get_prefectures",
    "get_cities",
]

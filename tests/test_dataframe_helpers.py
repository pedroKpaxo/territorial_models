import geopandas as gpd
from shapely.geometry import Point

from territorial_models.dataframe_helpers import (
    create_cities_from_dataframe,
    create_states_from_dataframe,
)
from territorial_models.schemas.city import BrazilianCityGeometry
from territorial_models.schemas.states import BrazilianStateGeometry


def _states_gdf():
    return gpd.GeoDataFrame(
        {
            "code": ["35"],
            "name": ["São Paulo"],
            "sigla": ["SP"],
            "region": ["Sudeste"],
            "geometry": [Point(-46.6, -23.5)],
        }
    )


def _cities_gdf():
    return gpd.GeoDataFrame(
        {
            "code": ["3550308"],
            "name": ["São Paulo"],
            "state": [
                {"sigla": "SP", "name": "São Paulo", "code": "35", "region": "Sudeste"}
            ],
            "geometry": [Point(-46.6, -23.5)],
        }
    )


def test_create_states_from_dataframe_builds_state_geometry_models():
    states = create_states_from_dataframe(_states_gdf())
    assert len(states) == 1
    assert isinstance(states[0], BrazilianStateGeometry)
    assert states[0].code == "35"
    assert states[0].geometry["type"] == "Point"


def test_create_cities_from_dataframe_builds_city_geometry_models():
    cities = create_cities_from_dataframe(_cities_gdf())
    assert len(cities) == 1
    assert isinstance(cities[0], BrazilianCityGeometry)
    assert cities[0].name == "São Paulo"
    assert cities[0].geometry["type"] == "Point"

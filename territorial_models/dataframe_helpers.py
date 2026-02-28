import geopandas as gpd
from shapely.geometry import mapping

from .schemas.city import BrazilianCityGeometry
from .schemas.states import BrazilianStateGeometry


def create_states_from_series(series: gpd.GeoSeries) -> BrazilianStateGeometry:
    dict_series = series.to_dict()
    geometry = mapping(series.geometry)
    dict_series["geometry"] = geometry
    return BrazilianStateGeometry(**dict_series)


def create_cities_from_series(series: gpd.GeoSeries) -> BrazilianCityGeometry:
    dict_series = series.to_dict()
    geometry = mapping(series.geometry)
    dict_series["geometry"] = geometry
    return BrazilianCityGeometry(**dict_series)


def create_cities_from_dataframe(df: gpd.GeoDataFrame) -> list[BrazilianCityGeometry]:
    return df.apply(create_cities_from_series, axis=1).tolist()


def create_states_from_dataframe(df: gpd.GeoDataFrame) -> list[BrazilianStateGeometry]:
    return df.apply(create_states_from_series, axis=1).tolist()

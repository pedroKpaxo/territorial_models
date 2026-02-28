from typing import Optional

from .base import BaseGeometricModel, TimeStampedModel
from pydantic import AliasChoices, Field

from .state_city_tags import BrazilianStateTag


class BrazilianCity(TimeStampedModel):
    """
    The main model to handle brazilian citiy.
    """

    code: str = Field(
        alias=AliasChoices("code", "CD_MUNICIPIO"), description="City code"
    )
    name: str = Field(
        alias=AliasChoices("name", "NM_MUNICIPIO"), description="City name"
    )
    state: BrazilianStateTag = Field(..., description="Identifier of the state;")
    short_description: Optional[str] = Field(None, description="Short description")
    is_capital: Optional[bool] = Field(False, description="Is capital of the state.")
    population: Optional[int] = Field(False, description="Population of the city")


class BrazilianCityGeometry(BaseGeometricModel, BrazilianCity):
    """
    A model that extends the Brazilian city and adds the geometry.
    """

class BrazilianCityResponse(BrazilianCity):
    """
    A model to handle the response of the city endpoints, with the geometry as an optional field.
    """

    geometry: Optional[dict] = Field(None, description="Geometry of the city")
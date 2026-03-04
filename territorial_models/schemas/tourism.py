from typing import Optional

from pydantic import Field

from .state_city_tags import BrazilianCityTag, BrazilianStateCapitalTag
from .base import TimeStampedModel


class TouristicalCircuit(TimeStampedModel):
    """
    A model representing a touristic circuit, like Chapada Diamantina, that could span multiple cities.
    """

    name: str = Field(..., description="Name of the touristic circuit")
    theme_tags: Optional[list[str]] = Field(
        None,
        description="List of thematic tags associated with the touristic circuit",
        examples=["nature", "adventure", "wine", "historical"],
    )
    google_place_id: Optional[str] = Field(
        None, description="Google Place ID for external referencing"
    )
    description: Optional[str] = Field(
        None, description="Brief description of the touristic circuit"
    )
    states: Optional[list[BrazilianStateCapitalTag]] = Field(
        None, description="ID of the state where the touristic circuit is located"
    )
    cities: Optional[list[BrazilianCityTag]] = Field(
        None, description="List of city IDs this touristic circuit spans"
    )
    places: Optional[list[dict]] = Field(
        None,
        description="List of key places or attractions within the touristic circuit",
    )

    coordinates: Optional[dict] = Field(
        None, description="Geographical coordinates (latitude/longitude)"
    )
    area_km2: Optional[float] = Field(
        None,
        description="Total area covered by the touristic circuit in square kilometers",
    )
    attractions: Optional[list[str]] = Field(
        None, description="List of attractions within the touristic circuit"
    )

    website: Optional[str] = Field(None, description="Official website or tourism link")

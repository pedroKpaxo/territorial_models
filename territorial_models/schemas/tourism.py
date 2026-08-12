
from pydantic import Field

from .base import TimeStampedModel
from .state_city_tags import BrazilianCityTag, BrazilianStateCapitalTag


class TouristicalCircuit(TimeStampedModel):
    """
    A model representing a touristic circuit, like Chapada Diamantina,
    that could span multiple cities.
    """

    name: str = Field(..., description="Name of the touristic circuit")
    theme_tags: list[str] | None = Field(
        None,
        description="List of thematic tags associated with the touristic circuit",
        examples=["nature", "adventure", "wine", "historical"],
    )
    google_place_id: str | None = Field(
        None, description="Google Place ID for external referencing"
    )
    description: str | None = Field(
        None, description="Brief description of the touristic circuit"
    )
    states: list[BrazilianStateCapitalTag] | None = Field(
        None, description="ID of the state where the touristic circuit is located"
    )
    cities: list[BrazilianCityTag] | None = Field(
        None, description="List of city IDs this touristic circuit spans"
    )
    places: list[dict] | None = Field(
        None,
        description="List of key places or attractions within the touristic circuit",
    )

    coordinates: dict | None = Field(
        None, description="Geographical coordinates (latitude/longitude)"
    )
    area_km2: float | None = Field(
        None,
        description="Total area covered by the touristic circuit in square kilometers",
    )
    attractions: list[str] | None = Field(
        None, description="List of attractions within the touristic circuit"
    )

    website: str | None = Field(None, description="Official website or tourism link")

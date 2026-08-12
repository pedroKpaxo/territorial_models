from pydantic import Field

from .base import TimeStampedModel
from .state_city_tags import BrazilianCityTag, BrazilianStateCapitalTag


class BrazilianRegion(TimeStampedModel):
    """
    A model to encapsulate states of one region!
    """

    name: str = Field(description="Name of the region")
    states: list[BrazilianStateCapitalTag] = Field(
        description="List of states in the region"
    )
    major_cities: list[BrazilianCityTag] = Field(
        description="List of major cities in the region, for quick reference"
    )

from .base import TimeStampedModel
from pydantic import Field

from .state_city_tags import BrazilianStateRegionTag


class BrazilianRegion(TimeStampedModel):
    """
    A model to encapsulate states of one region!
    """

    name: str = Field(description="Name of the region")
    states: list[BrazilianStateRegionTag] = Field(description="List of states in the region")

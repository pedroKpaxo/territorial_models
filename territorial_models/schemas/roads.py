
from pydantic import BaseModel, Field


class HighwayCenters(BaseModel):
    name: str = Field(..., alias="road_name")
    cities: list[str] = Field(
        default_factory=list, description="List of cities the road passes through"
    )
    short_description: str | None = Field(
        None, description="Short description of the road"
    )
    states: list[str] = Field(
        default_factory=list, description="List of states the road passes through"
    )

    class Config:
        description = "Highway centers in Brazil"

from typing import List, Optional

from pydantic import BaseModel, Field


class HighwayCenters(BaseModel):
    name: str = Field(..., alias="road_name")
    cities: List[str] = Field(
        default_factory=list, description="List of cities the road passes through"
    )
    short_description: Optional[str] = Field(
        None, description="Short description of the road"
    )
    states: List[str] = Field(
        default_factory=list, description="List of states the road passes through"
    )

    class Config:
        description = "Highway centers in Brazil"

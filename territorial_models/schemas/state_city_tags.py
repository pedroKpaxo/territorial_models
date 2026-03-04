from typing import Optional
from enum import Enum

from pydantic import BaseModel, Field


class CityTierEnum(str, Enum):
    CAPITAL = "capital"
    REGIONAL_HUB = "regional_hub"
    LOCAL_CENTER = "local_center"
    HISTORIC_SITE = "historic_site"
    OTHER = "other"


class BrazilianStateTag(BaseModel):
    """
    A tag of the state to be embedded on the city model
    """

    sigla: str = Field(..., description="State short name.", examples=["PE", "SP"])
    name: str = Field(..., description="State name", examples=["Pernambuco"])
    code: str = Field(..., description="State code", examples=["11"])
    region: str = Field(..., description="Region name", examples=["Northeast"])


class BrazilianCityTag(BaseModel):
    """
    Short model for embedding major cities on state model.
    """

    code: str = Field(description="City code")
    name: str = Field(description="City name")
    tier: Optional[CityTierEnum] = Field(
        None,
        description="City tier based on population and economic indicators (1, 2, 3, ...)",
    )


class BrazilianStateCapitalTag(BrazilianStateTag):
    """
    State tag with capital added.
    """

    capital: BrazilianCityTag = Field(..., description="Capital of the state")

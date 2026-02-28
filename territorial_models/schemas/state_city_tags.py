from pydantic import BaseModel, Field


class BrazilianStateTag(BaseModel):
    """
    A tag of the state to be embedded on the city model
    """

    sigla: str = Field(..., description="State short name.", examples="PE, SP")
    name: str = Field(..., description="State name", examples="Pernambuco")
    code: str = Field(..., description="State name", examples="11")
    region: str = Field(..., description="Region name")


class BrazilianCityTag(BaseModel):
    """
    Short model for embedding major cities on state model.
    """

    code: str = Field(description="City code")
    name: str = Field(description="City name")


class BrazilianStateRegionTag(BrazilianStateTag):
    """
    State tag with capital added.
    """

    capital: BrazilianCityTag = Field(..., description="Capital of the state")

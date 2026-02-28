from typing import List, Optional

from pydantic import BaseModel, Field

from .state_city_tags import BrazilianCityTag, BrazilianStateRegionTag


class Place(BaseModel):
    """
    A model representing a place, like Chapada Diamantina, that could span multiple cities.
    """

    name: str = Field(..., description="Name of the place")
    description: Optional[str] = Field(
        None, description="Brief description of the place"
    )
    states: Optional[List[BrazilianStateRegionTag]] = Field(
        None, description="ID of the state where the place is located"
    )
    major_cities: Optional[List[BrazilianCityTag]] = Field(
        None, description="List of city IDs this place spans"
    )

    coordinates: Optional[dict] = Field(
        None, description="Geographical coordinates (latitude/longitude)"
    )
    area_km2: Optional[float] = Field(
        None, description="Total area covered by the place in square kilometers"
    )
    attractions: Optional[List[str]] = Field(
        None, description="List of attractions within the place"
    )
    google_place_id: Optional[str] = Field(
        None, description="Google Place ID for external referencing"
    )
    website: Optional[str] = Field(None, description="Official website or tourism link")
    established: Optional[int] = Field(
        None, description="Year when the place was established or declared"
    )
    image_url: Optional[str] = Field(
        None, description="URL to an image representing the place"
    )

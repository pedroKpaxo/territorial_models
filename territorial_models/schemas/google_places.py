from __future__ import annotations

from typing import Optional

from pydantic import AliasChoices, BaseModel, Field, field_validator, model_validator

from .base import GeoPoint, HasId, TimeStampedModel


# ----------------------------
# Optional: Seed metadata
# ----------------------------
class PlaceSeed(BaseModel):
    """
    Metadata about the seed that generated this place, if applicable.
    Or the object that you used as input to search for this place in Google Places.
    Useful for traceability and debugging of your seed-based ingestion.

    Example:
    {
    "city": "Ubatuba",
    "name": "Praia da Almada",
    "state_code": "SP"
    }
    """

    city: str = Field(..., description="Seed city name, e.g. Ubatuba")
    name: str = Field(..., description="Seed place name, e.g. Praia da Almada")
    state_code: str = Field(..., description="State code, e.g. SP")


class BrazilianPlace(TimeStampedModel):
    """
    Generic Google Place stored in Mongo.
    Compatible with your existing documents and your typing-dict output.
    """

    model_config = {
        "from_attributes": True,
    }

    google_place_id: str = Field(
        alias=AliasChoices("googlePlaceId", "google_place_id", "place_id", "id"),
        description="Google Place ID (ChIJ...)",
    )

    name: Optional[str] = Field(
        default=None,
        alias=AliasChoices("name", "displayName"),
        description="Place name",
    )

    address: Optional[str] = Field(
        default=None,
        alias=AliasChoices("address", "formattedAddress", "formatted_address"),
        description="Formatted address",
    )

    types: list[str] = Field(
        default_factory=list,
        alias=AliasChoices("types", "placeTypes"),
        description="Google place types",
    )

    rating: Optional[float] = Field(
        default=None,
        alias=AliasChoices("rating"),
        description="Average rating",
        ge=0.0,
        le=5.0,
    )

    user_rating_count: Optional[int] = Field(
        default=None,
        alias=AliasChoices("userRatingCount", "user_rating_count"),
        description="Number of user ratings",
        ge=0,
    )

    google_maps_uri: Optional[str] = Field(
        default=None,
        alias=AliasChoices("googleMapsUri", "google_maps_uri"),
        description="Google Maps URL",
    )

    website_uri: Optional[str] = Field(
        default=None,
        alias=AliasChoices("websiteUri", "website_uri"),
        description="Website URL",
    )

    business_status: Optional[str] = Field(
        default=None,
        alias=AliasChoices("businessStatus", "business_status"),
        description="Business status enum as string",
    )

    location: Optional[GeoPoint] = Field(
        default=None,
        alias=AliasChoices("location"),
        description="GeoJSON point for Mongo 2dsphere index, with coordinates [lng, lat]",
        examples=[
            {"location": {"type": "Point", "coordinates": [-45.123, -23.456]}},
            {"location": {"lat": -23.456, "lng": -45.123}},
        ],
    )

    # Link back to city
    city_code: Optional[str] = Field(
        default=None,
        alias=AliasChoices("cityCode", "city_code", "city.code"),
        description="IBGE city code",
    )
    city_name: Optional[str] = Field(
        default=None,
        alias=AliasChoices("cityName", "city_name", "city.name"),
        description="City name",
    )
    state_code: Optional[str] = Field(
        default=None,
        alias=AliasChoices("stateCode", "state_code", "city.state_code"),
        description="State code, e.g. SP",
    )

    category: Optional[str] = Field(
        default=None,
        alias=AliasChoices("category"),
        description="Your internal category tag (nearby, beach_seed, ...)",
    )
    source: Optional[str] = Field(
        default=None,
        alias=AliasChoices("source"),
        description="Source identifier (google_places_new_nearby, ...)",
    )

    seed: Optional[PlaceSeed] = Field(
        default=None,
        alias=AliasChoices("seed"),
        description="Optional seed metadata when ingested by seed list",
    )

    @field_validator("types")
    @classmethod
    def normalize_types(cls, v: list[str]) -> list[str]:
        # normalize to lowercase + unique while preserving order
        seen = set()
        out: list[str] = []
        for t in v or []:
            tt = str(t).strip().lower()
            if tt and tt not in seen:
                seen.add(tt)
                out.append(tt)
        return out


# ----------------------------
# Beach specialization
# ----------------------------
class BrazilianBeachPlace(BrazilianPlace):
    """
    A Place that must be a beach (enforced by types).
    Use this for documents like your 'Praia da Almada' example.
    """

    category: str = Field(
        default="beach_seed",
        alias=AliasChoices("category"),
        description="Beach category tag",
    )

    @model_validator(mode="after")
    def enforce_beach_type(self) -> "BrazilianBeachPlace":
        # Must contain 'beach' OR 'natural_feature'
        allowed = {"beach", "natural_feature"}
        if not set(self.types or []).intersection(allowed):
            raise ValueError(
                f"BrazilianBeachPlace requires types to include one of {sorted(allowed)}; got={self.types}"
            )
        return self


# ----------------------------
# Optional: API output typing-dict shape
# (matches what you build from the Google response)
# ----------------------------
class PlaceLocationLatLng(BaseModel):
    lat: Optional[float] = None
    lng: Optional[float] = None


class PlaceTypedDictLike(BaseModel):
    """
    If you want a strict model that matches the structure you return in snapshots:
      {
        "id": ...,
        "name": ...,
        "address": ...,
        "types": [...],
        "location": {"lat": ..., "lng": ...},
        ...
      }
    """

    id: str
    name: Optional[str] = None
    address: Optional[str] = None
    types: list[str] = Field(default_factory=list)
    location: PlaceLocationLatLng = Field(default_factory=PlaceLocationLatLng)
    rating: Optional[float] = None
    userRatingCount: Optional[int] = None
    googleMapsUri: Optional[str] = None
    websiteUri: Optional[str] = None
    businessStatus: Optional[str] = None

    @field_validator("types")
    @classmethod
    def normalize_types(cls, v: list[str]) -> list[str]:
        seen = set()
        out: list[str] = []
        for t in v or []:
            tt = str(t).strip().lower()
            if tt and tt not in seen:
                seen.add(tt)
                out.append(tt)
        return out


class BeachTypedDictLike(PlaceTypedDictLike):
    @model_validator(mode="after")
    def enforce_beach_type(self) -> "BeachTypedDictLike":
        allowed = {"beach", "natural_feature"}
        if not set(self.types or []).intersection(allowed):
            raise ValueError(
                "BeachTypedDictLike requires types to include 'beach' or 'natural_feature'"
            )
        return self


class BrazilianPlaceRead(HasId):
    google_place_id: str = Field(
        alias=AliasChoices("googlePlaceId", "google_place_id", "place_id", "id"),
        description="Google Place ID (ChIJ...)",
    )
    name: Optional[str] = None
    city_name: Optional[str] = Field(
        default=None,
        alias=AliasChoices("cityName", "city_name", "city.name"),
        description="City name",
    )
    model_config = {
        "populate_by_name": True,
        "from_attributes": True,
    }


class CityPlacesGroup(BaseModel):
    cityCode: str
    cityName: str
    count: int
    places: list[BrazilianPlaceRead]


class StatePlacesResponse(BaseModel):
    byCity: bool = False
    places: Optional[list[BrazilianPlaceRead]] = None
    cities: Optional[list[CityPlacesGroup]] = None

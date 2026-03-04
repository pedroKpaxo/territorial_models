from datetime import datetime
from typing import Annotated, Optional
from typing_extensions import Literal

from bson import ObjectId
from pydantic import (
    BaseModel,
    BeforeValidator,
    Field,
    field_validator,
)

from territorial_models.utils import utc_now

PyObjectId = Annotated[
    str, BeforeValidator(lambda v: str(v) if isinstance(v, ObjectId) else v)
]


class HasId(BaseModel):
    """
    A abstract model to handle MongoDB responses
    """

    id: Optional[PyObjectId] = Field(None, alias="_id")

    model_config = {
        "arbitrary_types_allowed": True,
        "json_encoders": {ObjectId: lambda v: str(v)},
    }


class BaseGeometricModel(BaseModel):
    """
    A base Abstract model to use with geometric models
    """

    geometry: dict


class TimeStampedModel(HasId):
    """
    Model with id field and created_at, and updated at.
    """

    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)
    deleted_at: Optional[datetime] = Field(
        default=None, description="Soft delete timestamp"
    )

    def save(self):
        """
        Updates the updated_at field.
        """
        self.updated_at = utc_now()


# ----------------------------
# GeoJSON Point for Mongo
# ----------------------------
class GeoPoint(BaseModel):
    """
    GeoJSON Point for MongoDB 2dsphere index.
        Must have "type": "Point" and "coordinates": [lng, lat].
        Example:
        {
        "type": "Point",
        "coordinates": [-45.123, -23.456]
        }
    """

    type: Literal["Point"] = Field(default="Point")
    coordinates: list[float] = Field(
        ...,
        description="GeoJSON coordinates [lng, lat]",
        min_length=2,
        max_length=2,
    )

    @property
    def lng(self) -> float:
        return float(self.coordinates[0])

    @property
    def lat(self) -> float:
        return float(self.coordinates[1])

    @field_validator("coordinates")
    @classmethod
    def validate_coordinates(cls, v: list[float]) -> list[float]:
        if len(v) != 2:
            raise ValueError("GeoPoint.coordinates must be [lng, lat]")
        lng, lat = float(v[0]), float(v[1])
        if not (-180.0 <= lng <= 180.0):
            raise ValueError("Invalid longitude")
        if not (-90.0 <= lat <= 90.0):
            raise ValueError("Invalid latitude")
        return [lng, lat]

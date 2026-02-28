from datetime import datetime
from typing import Annotated, Optional

from bson import ObjectId
from pydantic import BaseModel, BeforeValidator, Field, field_serializer

from territorial_models.utils import utc_now

PyObjectId = Annotated[str, BeforeValidator(str)]


class HasId(BaseModel):
    """
    A abstract model to handle MongoDB responses
    """

    id: Optional[ObjectId] = Field(None, alias="_id")

    model_config = {
        "arbitrary_types_allowed": True,
    }

    @field_serializer("id", when_used="json", check_fields=True)
    def serialize_object_id(self, value: ObjectId) -> str:
        if not value:
            return
        return str(value)

    def insert_dump(self):
        """Exclude '_id' when dumping for MongoDB insertion."""
        return self.model_dump(mode="json", exclude={"id"})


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
    model_config = {
        "from_attributes": True,
    }

    def save(self):
        """
        Updates the updated_at field.
        """
        self.updated_at = utc_now()

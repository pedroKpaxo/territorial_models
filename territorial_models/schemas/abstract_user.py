from typing import TypeVar

from pydantic import EmailStr, Field

from .base import TimeStampedModel


class AbstractUser(TimeStampedModel):
    email: EmailStr
    password: str
    is_staff: bool = Field(default=False, description="Is the user part of the staff?")


# Create a TypeVar for generic user models
TUser = TypeVar("TUser", bound=AbstractUser)

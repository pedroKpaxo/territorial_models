from typing import List, Optional

from .abstract_user import AbstractUser
from .base import TimeStampedModel
from pydantic import Field, HttpUrl, model_validator


class UserProfileModel(TimeStampedModel):
    bio: Optional[str] = Field(
        None, max_length=300, description="Short bio of the user"
    )
    profile_picture_url: Optional[HttpUrl] = Field(
        None, description="URL to the user's profile picture"
    )
    social_links: Optional[List[HttpUrl]] = Field(
        None, description="List of user's social media profile links"
    )
    city: Optional[str] = Field(None, description="User's city")
    preferred_language: Optional[str] = Field(
        None, description="User's preferred language"
    )
    timezone: Optional[str] = Field(None, description="User's timezone")
    settings: Optional[dict] = Field(
        default_factory=dict,
        description="User's customizable settings, such as theme preferences",
    )


class BaseUserModel(AbstractUser):
    is_active: bool = Field(default=True, description="Is the user account active?")
    is_admin: bool = Field(default=False, description="Is the user admin?")
    profile: UserProfileModel = Field(None)

    @model_validator(mode="before")
    def populate_username(cls, values: dict):
        email = values.get("email")
        username = values.get("username")
        profile = values.get("profile")
        if not username:
            values["username"] = email  # Set username to email if it's not provided

        if not profile:
            values["profile"] = UserProfileModel()
        return values

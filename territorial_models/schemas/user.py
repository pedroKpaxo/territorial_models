
from pydantic import Field, HttpUrl, model_validator

from .abstract_user import AbstractUser
from .base import TimeStampedModel


class UserProfileModel(TimeStampedModel):
    bio: str | None = Field(
        None, max_length=300, description="Short bio of the user"
    )
    profile_picture_url: HttpUrl | None = Field(
        None, description="URL to the user's profile picture"
    )
    social_links: list[HttpUrl] | None = Field(
        None, description="List of user's social media profile links"
    )
    city: str | None = Field(None, description="User's city")
    preferred_language: str | None = Field(
        None, description="User's preferred language"
    )
    timezone: str | None = Field(None, description="User's timezone")
    settings: dict | None = Field(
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

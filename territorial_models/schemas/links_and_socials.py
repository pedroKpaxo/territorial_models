from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field, HttpUrl, field_validator

from .base import TimeStampedModel


class LinkCategory(str, Enum):
    SOCIAL = "social"
    VIDEO = "video"
    IMAGE = "image"
    DOCUMENT = "document"
    RSS = "rss"
    OTHER = "other"


class Link(TimeStampedModel):
    """
    Class that represents a single link.
    It has the URL, a category, and description.
    """

    url: HttpUrl = Field(..., description="Link to a website or asset.")
    category: LinkCategory = Field(
        ..., description="Category of the link", max_digits=15
    )
    description: Optional[str] = Field(
        None, description="A short description of the field", max_digits=150
    )


LinksList = List[Link]


class Links(BaseModel):
    """
    A list of links.
    """

    links: LinksList = Field(
        default_factory=list, description="Links related to the model"
    )


class SocialLink(Link):
    """
    Class that represents a single social link.
    By default, it has the catgory already setted, and an extra field for the network name.
    """

    category: LinkCategory = LinkCategory.SOCIAL
    network_name: Optional[str] = Field(
        None, description="Name of the social network name", examples="Instagram"
    )

    @field_validator("category")
    def ensure_social_category(cls, v):
        if v != LinkCategory.SOCIAL:
            raise ValueError('Category must be "Social" for a SocialLink')
        return v


class RSSLink(Link):
    """
    Class that represents a single RSS link.
    By default, it has the catgory already setted.
    """

    category: LinkCategory = LinkCategory.RSS

    @field_validator("category")
    def ensure_social_category(cls, v):
        if v != LinkCategory.RSS:
            raise ValueError('Category must be "RSS" for a RSS Link')
        return v


class SocialProfiles(BaseModel):
    """
    Schema to hold the social profiles of an user or company.
    """

    links: List[SocialLink] = Field(None, description="List of social profile links")


class RSSLinks(BaseModel):
    """
    Schema to handle several RSS links
    """

    links: List[RSSLink] = Field(None, description="List of rss related to the model")

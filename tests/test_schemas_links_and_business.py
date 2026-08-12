import pytest
from pydantic import ValidationError

from territorial_models.schemas.business import AbstractBusinessModel
from territorial_models.schemas.links_and_socials import (
    Link,
    LinkCategory,
    RSSLink,
    SocialLink,
)


def test_social_link_defaults_to_social_category():
    link = SocialLink(url="https://instagram.com/example", network_name="Instagram")
    assert link.category == LinkCategory.SOCIAL


def test_social_link_rejects_non_social_category():
    with pytest.raises(ValidationError):
        SocialLink(url="https://instagram.com/example", category=LinkCategory.VIDEO)


def test_rss_link_defaults_to_rss_category():
    link = RSSLink(url="https://example.com/feed.xml")
    assert link.category == LinkCategory.RSS


def test_rss_link_rejects_non_rss_category():
    with pytest.raises(ValidationError):
        RSSLink(url="https://example.com/feed.xml", category=LinkCategory.DOCUMENT)


def test_link_requires_valid_url():
    with pytest.raises(ValidationError):
        Link(url="not-a-url", category=LinkCategory.OTHER)


def test_abstract_business_model_validates_email():
    business = AbstractBusinessModel(name="Example Business", email="info@example.com")
    assert business.email == "info@example.com"


def test_abstract_business_model_rejects_invalid_email():
    with pytest.raises(ValidationError):
        AbstractBusinessModel(name="Example Business", email="not-an-email")

import pytest
from pydantic import ValidationError

from territorial_models.schemas.google_places import BrazilianBeachPlace, BrazilianPlace


def test_brazilian_place_accepts_camel_case_google_response_keys():
    place = BrazilianPlace(
        googlePlaceId="ChIJ123",
        displayName="Praia da Almada",
        formattedAddress="Ubatuba, SP",
        placeTypes=["Beach", "beach", "Natural_Feature"],
    )
    assert place.google_place_id == "ChIJ123"
    assert place.name == "Praia da Almada"
    # types are normalized to lowercase and deduplicated, order preserved
    assert place.types == ["beach", "natural_feature"]


def test_brazilian_beach_place_requires_beach_type():
    with pytest.raises(ValidationError):
        BrazilianBeachPlace(googlePlaceId="ChIJ123", types=["restaurant"])


def test_brazilian_beach_place_accepts_natural_feature_type():
    place = BrazilianBeachPlace(googlePlaceId="ChIJ123", types=["natural_feature"])
    assert place.category == "beach_seed"

import pytest
from bson import ObjectId
from pydantic import ValidationError

from territorial_models.schemas.base import GeoPoint, HasId, TimeStampedModel


def test_has_id_accepts_object_id_and_stringifies():
    oid = ObjectId()
    model = HasId(_id=oid)
    assert model.id == str(oid)
    assert isinstance(model.id, str)


def test_has_id_defaults_to_none():
    assert HasId().id is None


def test_timestamped_model_sets_created_and_updated_at():
    model = TimeStampedModel()
    assert model.created_at is not None
    assert model.updated_at is not None
    assert model.deleted_at is None


def test_timestamped_model_save_updates_updated_at():
    model = TimeStampedModel()
    original_updated_at = model.updated_at
    model.save()
    assert model.updated_at >= original_updated_at


def test_geo_point_defaults_type_to_point():
    point = GeoPoint(coordinates=[-45.123, -23.456])
    assert point.type == "Point"
    assert point.lng == -45.123
    assert point.lat == -23.456


@pytest.mark.parametrize(
    "coordinates",
    [
        [200.0, 0.0],  # longitude out of range
        [0.0, 95.0],  # latitude out of range
    ],
)
def test_geo_point_rejects_out_of_range_coordinates(coordinates):
    with pytest.raises(ValidationError):
        GeoPoint(coordinates=coordinates)


def test_geo_point_requires_exactly_two_coordinates():
    with pytest.raises(ValidationError):
        GeoPoint(coordinates=[1.0])

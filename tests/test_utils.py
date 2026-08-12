from datetime import UTC

from pydantic import BaseModel, Field

from territorial_models.utils import (
    get_projection_from_model,
    mongo_read_shape_stages,
    slugify,
    utc_now,
)


def test_slugify_lowercases_and_replaces_spaces():
    assert slugify("São Paulo City") == "são_paulo_city"


def test_slugify_no_spaces_is_noop_besides_case():
    assert slugify("ALREADY_SLUG") == "already_slug"


def test_utc_now_is_timezone_aware_utc():
    now = utc_now()
    assert now.tzinfo == UTC


class _Sample(BaseModel):
    id: str = Field(alias="_id")
    name: str
    state_code: str = Field(alias="stateCode")


def test_get_projection_from_model_uses_aliases():
    projection = get_projection_from_model(_Sample)
    assert projection == {"_id": 1, "name": 1, "stateCode": 1}


def test_mongo_read_shape_stages_builds_add_fields_and_project():
    stages = mongo_read_shape_stages(_Sample)
    assert stages[0] == {"$addFields": {"id": {"$toString": "$_id"}}}
    project = stages[1]["$project"]
    assert project["_id"] == 0
    assert project["id"] == 1
    assert project["name"] == 1
    assert project["state_code"] == 1

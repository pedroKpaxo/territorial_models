from datetime import datetime, timezone
from functools import partial

from pydantic import BaseModel

utc_now = partial(datetime.now, timezone.utc)
"""Utility function to create a datetime now using utc."""


def slugify(text: str) -> str:
    """
    This function will convert the text into a slug.
    """
    return text.lower().replace(" ", "_")


def get_projection_from_model(model: type[BaseModel]) -> dict[str, int]:
    return {field.alias or name: 1 for name, field in model.model_fields.items()}


def mongo_read_shape_stages(model: type[BaseModel]) -> list[dict]:
    # pydantic v2
    fields = list(model.model_fields.keys())  # ["id", "stateCode", ...]
    # build $project: include these fields, exclude _id
    proj = {f: 1 for f in fields if f != "id"}
    proj["_id"] = 0
    proj["id"] = 1
    return [
        {"$addFields": {"id": {"$toString": "$_id"}}},
        {"$project": proj},
    ]

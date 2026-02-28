from datetime import datetime, timezone
from functools import partial

utc_now = partial(datetime.now, timezone.utc)
"""Utility function to create a datetime now using utc."""


def slugify(text: str) -> str:
    """
    This function will convert the text into a slug.
    """
    return text.lower().replace(" ", "_")

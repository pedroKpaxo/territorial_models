from .base import TimeStampedModel


class IndustrialPark(TimeStampedModel):
    address: dict
    name: str
    industry: str

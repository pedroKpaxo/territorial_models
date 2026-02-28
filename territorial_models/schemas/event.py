import datetime

from pydantic import BaseModel, Field


class Venue(BaseModel):
    """
    A model for the venue of an event.
    """

    name: str
    city: str
    state: str = Field(None, title="State", max_length=2)
    zip: str = Field(None, title="zipcode")
    country: str = Field("BR", title="Country", max_length=3)
    address: str = Field(None, title="Street Address")


class EventBase(BaseModel):
    name: str
    description: str = Field(None, title="Event Description")
    venue: Venue = Field(None, title="Event Venue")
    start_date: datetime.datetime = Field(None, title="Event Start Date")
    end_date: datetime.datetime = Field(None, title="Event End Date")

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    computed_field,
    field_validator
) 

class CreateTicketRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    priority: Literal["low", "medium", "high"]
    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str):
        value = value.strip()

        if not value:
            raise ValueError("Title cannot be empty.")

        return value

class UpdateTicketRequest(BaseModel):
    title: str
    priority: Literal["low", "medium", "high"]
    status: Literal["open", "closed"]

class TicketResponse(BaseModel):
    id: UUID
    title: str
    priority: Literal["low", "medium", "high"]
    status: Literal["open", "closed"]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def is_open(self) -> bool:
        return self.status == "open"

class SummarizeRequest(BaseModel):
    ticket_description: str = Field(min_length=10, max_length=5_000)
 
class SummarizeResponse(BaseModel):
    summary: str
    suggested_response: str
from pydantic import BaseModel

from .enums import Source, Status


class CreateIncidentInput(BaseModel):
    description: str
    source: Source


class UpdateIncidentInput(CreateIncidentInput):
    status: Status

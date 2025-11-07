from datetime import datetime

from pydantic import BaseModel, ConfigDict

from .enums import Source, Status


class IncidentDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    description: str
    status: Status
    source: Source
    created_at: datetime

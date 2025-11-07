from datetime import datetime
from enum import Enum as PyEnum


from sqlalchemy import Enum, func, text
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from ..connection import Base


class Status(PyEnum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class Source(PyEnum):
    OPERATOR = "OPERATOR"
    MONITORING = "MONITORING"
    PARTNER = "PARTNER"


class Incident(Base):
    __tablename__ = "incidents"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    description: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[Status] = mapped_column(
        Enum(Status), server_default=text("'OPEN'::status"), nullable=False
    )
    source: Mapped[Source] = mapped_column(Enum(Source), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), server_default=func.now()
    )

from enum import Enum


class Status(str, Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class Source(str, Enum):
    OPERATOR = "OPERATOR"
    MONITORING = "MONITORING"
    PARTNER = "PARTNER"

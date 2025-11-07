from typing import Literal, NotRequired, Required, TypedDict


type Source = Literal["OPERATOR", "MONITORING", "PARTNER"]
type Status = Literal["OPEN", "IN_PROGRESS", "RESOLVED", "CLOSED"]


class IncidentCreateParams(TypedDict):
    description: Required[str]
    source: Required[Source]


class IncidentUpdateParams(TypedDict):
    description: NotRequired[str]
    status: NotRequired[Status]
    source: NotRequired[Source]

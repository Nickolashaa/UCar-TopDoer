from functools import lru_cache

from ..services.incidents import IncidentService


@lru_cache(maxsize=1)
def get_incident_service() -> IncidentService:
    return IncidentService()

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from ..depends.database import get_session
from ..depends.incidents import get_incident_service
from ..exceptions import ObjectNotFoundError
from ..schemas.incidents import (
    CreateIncidentInput,
    IncidentDTO,
    Status,
    UpdateIncidentInput,
)
from ..services.incidents import IncidentService


router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.get(
    "/get/{incident_id}",
    response_model=IncidentDTO,
    summary="Get Incident by ID",
)
async def get_incident(
    incident_id: int,
    service: IncidentService = Depends(get_incident_service),
    session: AsyncSession = Depends(get_session),
) -> IncidentDTO:
    try:
        return await service.get(
            session=session,
            incident_id=incident_id,
        )
    except ObjectNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get(
    "/get_list",
    response_model=list[IncidentDTO],
    summary="Get List of Incidents",
)
async def get_incident_list(
    status: Status,
    service: IncidentService = Depends(get_incident_service),
    session: AsyncSession = Depends(get_session),
) -> list[IncidentDTO]:
    return await service.get_list(
        session=session,
        status=status,
    )


@router.post(
    "/create",
    response_model=IncidentDTO,
    summary="Create a New Incident",
)
async def create_incident(
    input: CreateIncidentInput,
    service: IncidentService = Depends(get_incident_service),
    session: AsyncSession = Depends(get_session),
) -> IncidentDTO:
    return await service.create(
        session=session,
        description=input.description,
        source=input.source.value,
    )


@router.put(
    "/update/{incident_id}",
    response_model=IncidentDTO,
    summary="Update an Existing Incident",
)
async def update_incident(
    incident_id: int,
    input: UpdateIncidentInput,
    service: IncidentService = Depends(get_incident_service),
    session: AsyncSession = Depends(get_session),
) -> IncidentDTO:
    try:
        return await service.update(
            session=session,
            incident_id=incident_id,
            description=input.description,
            status=input.status.value,
            source=input.source.value,
        )
    except ObjectNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.patch(
    "/update_status/{incident_id}",
    response_model=IncidentDTO,
    summary="Update Incident Status",
)
async def update_incident_status(
    incident_id: int,
    status: Status,
    service: IncidentService = Depends(get_incident_service),
    session: AsyncSession = Depends(get_session),
) -> IncidentDTO:
    try:
        return await service.update_status(
            session=session,
            incident_id=incident_id,
            status=status.value,
        )
    except ObjectNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

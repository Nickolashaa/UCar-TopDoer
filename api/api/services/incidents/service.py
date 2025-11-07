from typing import Unpack

from database.models.incidents import Incident

from sqlalchemy import insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from .types import (
    IncidentCreateParams,
    IncidentUpdateParams,
    Status as StrStatus,
)
from ...exceptions import ObjectNotFoundError
from ...schemas.incidents import IncidentDTO, Status


class IncidentService:
    async def get_or_none(
        self,
        session: AsyncSession,
        incident_id: int,
    ) -> IncidentDTO | None:
        stmt = select(Incident).where(Incident.id == incident_id)
        res = await session.execute(stmt)
        instance = res.scalar_one_or_none()
        if instance is None:
            return None
        return IncidentDTO.model_validate(obj=instance, from_attributes=True)

    async def get(
        self,
        session: AsyncSession,
        incident_id: int,
    ) -> IncidentDTO:
        incident = await self.get_or_none(session, incident_id)
        if incident is None:
            raise ObjectNotFoundError(
                f"Incident with id {incident_id} not found"
            )
        return incident

    async def get_list(
        self,
        session: AsyncSession,
        status: Status,
    ) -> list[IncidentDTO]:
        stmt = select(Incident).where(Incident.status == status)
        res = await session.execute(stmt)
        return [
            IncidentDTO.model_validate(obj=instance, from_attributes=True)
            for instance in res.scalars().all()
        ]

    async def create(
        self,
        session: AsyncSession,
        **values: Unpack[IncidentCreateParams],
    ) -> IncidentDTO:
        stmt = insert(Incident).values(**values).returning(Incident)
        res = await session.execute(stmt)
        return IncidentDTO.model_validate(
            obj=res.scalar_one(), from_attributes=True
        )

    async def update(
        self,
        session: AsyncSession,
        incident_id: int,
        **values: Unpack[IncidentUpdateParams],
    ) -> IncidentDTO:
        stmt = (
            update(Incident)
            .where(Incident.id == incident_id)
            .values(**values)
            .returning(Incident)
        )
        res = await session.execute(stmt)
        updated_instance = res.scalar_one_or_none()
        if updated_instance is None:
            raise ObjectNotFoundError(
                f"Incident with id {incident_id} not found"
            )
        return IncidentDTO.model_validate(
            obj=updated_instance, from_attributes=True
        )

    async def update_status(
        self,
        session: AsyncSession,
        incident_id: int,
        status: StrStatus,
    ) -> IncidentDTO:
        stmt = (
            update(Incident)
            .where(Incident.id == incident_id)
            .values(status=status)
            .returning(Incident)
        )
        res = await session.execute(stmt)
        updated_instance = res.scalar_one_or_none()
        if updated_instance is None:
            raise ObjectNotFoundError(
                f"Incident with id {incident_id} not found"
            )
        return IncidentDTO.model_validate(
            obj=updated_instance, from_attributes=True
        )

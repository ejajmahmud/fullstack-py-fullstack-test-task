from __future__ import annotations

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import Alert
from src.infrastructure.db.mappers import alert_to_domain, alert_to_orm
from src.infrastructure.db.models import AlertORM


class SqlAlchemyAlertRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list(self, *, limit: int | None = None, offset: int = 0) -> list[Alert]:
        stmt = select(AlertORM).order_by(AlertORM.created_at.desc())
        if offset:
            stmt = stmt.offset(offset)
        if limit is not None:
            stmt = stmt.limit(limit)
        result = await self._session.execute(stmt)
        return [alert_to_domain(orm) for orm in result.scalars().all()]

    async def add(self, alert: Alert) -> Alert:
        orm = alert_to_orm(alert)
        self._session.add(orm)
        await self._session.flush()
        await self._session.refresh(orm)
        return alert_to_domain(orm)

    async def delete_for_file(self, file_id: str) -> None:
        await self._session.execute(delete(AlertORM).where(AlertORM.file_id == file_id))

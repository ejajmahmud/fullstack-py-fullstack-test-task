from __future__ import annotations

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import StoredFile
from src.infrastructure.db.mappers import (
    apply_to_orm,
    stored_file_to_domain,
    stored_file_to_orm,
)
from src.infrastructure.db.models import StoredFileORM


class SqlAlchemyFileRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list(self, *, limit: int | None = None, offset: int = 0) -> list[StoredFile]:
        stmt = select(StoredFileORM).order_by(StoredFileORM.created_at.desc())
        if offset:
            stmt = stmt.offset(offset)
        if limit is not None:
            stmt = stmt.limit(limit)
        result = await self._session.execute(stmt)
        return [stored_file_to_domain(orm) for orm in result.scalars().all()]

    async def get(self, file_id: str) -> StoredFile | None:
        orm = await self._session.get(StoredFileORM, file_id)
        return stored_file_to_domain(orm) if orm else None

    async def add(self, file: StoredFile) -> StoredFile:
        orm = stored_file_to_orm(file)
        self._session.add(orm)
        await self._session.flush()
        await self._session.refresh(orm)
        return stored_file_to_domain(orm)

    async def update(self, file: StoredFile) -> StoredFile:
        orm = await self._session.get(StoredFileORM, file.id)
        if orm is None:
            raise LookupError(file.id)
        apply_to_orm(file, orm)
        await self._session.flush()
        await self._session.refresh(orm)
        return stored_file_to_domain(orm)

    async def delete(self, file_id: str) -> None:
        await self._session.execute(
            delete(StoredFileORM).where(StoredFileORM.id == file_id)
        )

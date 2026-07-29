from __future__ import annotations

from src.application.ports.unit_of_work import UnitOfWork
from src.domain.entities import StoredFile


class ListFilesUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, *, limit: int | None = None, offset: int = 0) -> list[StoredFile]:
        async with self._uow as uow:
            return await uow.files.list(limit=limit, offset=offset)

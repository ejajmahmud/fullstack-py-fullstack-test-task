from __future__ import annotations

from src.application.ports.unit_of_work import UnitOfWork
from src.domain.entities import StoredFile
from src.domain.errors import FileNotFound


class GetFileUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, file_id: str) -> StoredFile:
        async with self._uow as uow:
            file = await uow.files.get(file_id)
            if file is None:
                raise FileNotFound(file_id)
            return file

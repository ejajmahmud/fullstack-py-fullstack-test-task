from __future__ import annotations

from src.application.ports.unit_of_work import UnitOfWork
from src.domain.entities import StoredFile
from src.domain.errors import FileNotFound
from src.domain.value_objects import FileTitle


class UpdateFileTitleUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, *, file_id: str, raw_title: str) -> StoredFile:
        title = FileTitle.create(raw_title)
        async with self._uow as uow:
            file = await uow.files.get(file_id)
            if file is None:
                raise FileNotFound(file_id)
            file.title = title.value
            updated = await uow.files.update(file)
            await uow.commit()
            return updated

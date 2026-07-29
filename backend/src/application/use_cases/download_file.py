from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from src.application.ports.file_storage import FileStorage
from src.application.ports.unit_of_work import UnitOfWork
from src.domain.entities import StoredFile
from src.domain.errors import FileNotFound, StoredFileMissing


@dataclass(slots=True)
class DownloadInfo:
    file: StoredFile
    path: Path


class DownloadFileUseCase:
    def __init__(self, uow: UnitOfWork, storage: FileStorage) -> None:
        self._uow = uow
        self._storage = storage

    async def execute(self, file_id: str) -> DownloadInfo:
        async with self._uow as uow:
            file = await uow.files.get(file_id)
            if file is None:
                raise FileNotFound(file_id)

        if not await self._storage.exists(file.stored_name):
            raise StoredFileMissing(file_id)

        return DownloadInfo(file=file, path=self._storage.absolute_path(file.stored_name))

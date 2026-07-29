from __future__ import annotations

import mimetypes
from collections.abc import AsyncIterator
from pathlib import Path
from uuid import uuid4

from src.application.ports.file_storage import FileStorage
from src.application.ports.task_queue import TaskQueue
from src.application.ports.unit_of_work import UnitOfWork
from src.core.config import Settings
from src.domain.entities import StoredFile
from src.domain.enums import ProcessingStatus
from src.domain.errors import EmptyFile
from src.domain.value_objects import FileTitle


class UploadFileUseCase:
    """Upload a file with streaming I/O, then enqueue async processing.

    Memory usage is bounded by ``settings.UPLOAD_CHUNK_BYTES`` regardless of
    file size; the full payload is never materialised in RAM.
    """

    def __init__(
        self,
        *,
        uow: UnitOfWork,
        storage: FileStorage,
        queue: TaskQueue,
        settings: Settings,
    ) -> None:
        self._uow = uow
        self._storage = storage
        self._queue = queue
        self._settings = settings

    async def execute(
        self,
        *,
        raw_title: str,
        original_name: str | None,
        mime_type: str | None,
        chunks: AsyncIterator[bytes],
    ) -> StoredFile:
        title = FileTitle.create(raw_title)

        file_id = str(uuid4())
        suffix = Path(original_name or "").suffix
        stored_name = f"{file_id}{suffix}"

        bytes_written = await self._storage.save_stream(
            stored_name=stored_name,
            chunks=chunks,
            max_bytes=self._settings.MAX_UPLOAD_BYTES,
        )
        if bytes_written == 0:
            await self._storage.delete(stored_name)
            raise EmptyFile()

        resolved_mime = (
            mime_type
            or mimetypes.guess_type(stored_name)[0]
            or "application/octet-stream"
        )

        entity = StoredFile(
            id=file_id,
            title=title.value,
            original_name=original_name or stored_name,
            stored_name=stored_name,
            mime_type=resolved_mime,
            size=bytes_written,
            processing_status=ProcessingStatus.UPLOADED,
        )

        try:
            async with self._uow as uow:
                added = await uow.files.add(entity)
                await uow.commit()
        except BaseException:
            await self._storage.delete(stored_name)
            raise

        self._queue.enqueue_process_file(added.id)
        return added

from __future__ import annotations

import logging

from src.application.ports.file_storage import FileStorage
from src.application.ports.unit_of_work import UnitOfWork
from src.domain.errors import FileNotFound


logger = logging.getLogger(__name__)


class DeleteFileUseCase:
    """Delete a file in a transactionally-safe order.

    Order of operations:
      1. Open UoW transaction.
      2. Fetch the file row (404 if missing).
      3. Delete dependent alerts (defensive even with ON DELETE CASCADE).
      4. Delete the file row.
      5. Commit DB transaction.
      6. Only after commit succeeds, remove the bytes from the filesystem.

    This guarantees we never end up with a deleted blob and an orphaned DB row.
    """

    def __init__(self, uow: UnitOfWork, storage: FileStorage) -> None:
        self._uow = uow
        self._storage = storage

    async def execute(self, file_id: str) -> None:
        async with self._uow as uow:
            file = await uow.files.get(file_id)
            if file is None:
                raise FileNotFound(file_id)
            stored_name = file.stored_name
            await uow.alerts.delete_for_file(file_id)
            await uow.files.delete(file_id)
            await uow.commit()

        deleted = await self._storage.delete(stored_name)
        if not deleted:
            logger.warning(
                "Stored file was already missing on disk for file_id=%s", file_id
            )

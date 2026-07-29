from __future__ import annotations

import asyncio
import logging

from src.application.use_cases.process_file import ProcessFileUseCase
from src.core.config import get_settings
from src.infrastructure.db.unit_of_work import IsolatedUnitOfWork
from src.infrastructure.storage.local_fs import LocalFileSystemStorage
from src.infrastructure.tasks.celery_app import celery_app


logger = logging.getLogger(__name__)


@celery_app.task(name="src.infrastructure.tasks.process_file")
def process_file(file_id: str) -> None:
    asyncio.run(_run(file_id))


async def _run(file_id: str) -> None:
    settings = get_settings()
    storage = LocalFileSystemStorage(settings.STORAGE_DIR)
    uow = IsolatedUnitOfWork()
    use_case = ProcessFileUseCase(uow=uow, storage=storage, settings=settings)
    try:
        await use_case.execute(file_id)
    except Exception:
        logger.exception("process_file failed for %s", file_id)
        raise

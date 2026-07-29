from __future__ import annotations

from functools import lru_cache

from fastapi import Depends

from src.application.use_cases.delete_file import DeleteFileUseCase
from src.application.use_cases.download_file import DownloadFileUseCase
from src.application.use_cases.get_file import GetFileUseCase
from src.application.use_cases.list_alerts import ListAlertsUseCase
from src.application.use_cases.list_files import ListFilesUseCase
from src.application.use_cases.update_file_title import UpdateFileTitleUseCase
from src.application.use_cases.upload_file import UploadFileUseCase
from src.core.config import Settings, get_settings
from src.infrastructure.db.unit_of_work import SqlAlchemyUnitOfWork
from src.infrastructure.storage.local_fs import LocalFileSystemStorage
from src.infrastructure.tasks.queue import CeleryTaskQueue


@lru_cache(maxsize=1)
def _storage_singleton() -> LocalFileSystemStorage:
    return LocalFileSystemStorage(get_settings().STORAGE_DIR)


@lru_cache(maxsize=1)
def _queue_singleton() -> CeleryTaskQueue:
    return CeleryTaskQueue()


def get_storage() -> LocalFileSystemStorage:
    return _storage_singleton()


def get_queue() -> CeleryTaskQueue:
    return _queue_singleton()


def get_uow() -> SqlAlchemyUnitOfWork:
    return SqlAlchemyUnitOfWork()


def get_list_files_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> ListFilesUseCase:
    return ListFilesUseCase(uow=uow)


def get_list_alerts_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> ListAlertsUseCase:
    return ListAlertsUseCase(uow=uow)


def get_get_file_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> GetFileUseCase:
    return GetFileUseCase(uow=uow)


def get_update_file_title_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> UpdateFileTitleUseCase:
    return UpdateFileTitleUseCase(uow=uow)


def get_delete_file_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
    storage: LocalFileSystemStorage = Depends(get_storage),
) -> DeleteFileUseCase:
    return DeleteFileUseCase(uow=uow, storage=storage)


def get_download_file_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
    storage: LocalFileSystemStorage = Depends(get_storage),
) -> DownloadFileUseCase:
    return DownloadFileUseCase(uow=uow, storage=storage)


def get_upload_file_use_case(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
    storage: LocalFileSystemStorage = Depends(get_storage),
    queue: CeleryTaskQueue = Depends(get_queue),
    settings: Settings = Depends(get_settings),
) -> UploadFileUseCase:
    return UploadFileUseCase(uow=uow, storage=storage, queue=queue, settings=settings)

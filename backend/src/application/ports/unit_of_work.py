from __future__ import annotations

from typing import Protocol

from src.application.ports.alert_repository import AlertRepository
from src.application.ports.file_repository import FileRepository


class UnitOfWork(Protocol):
    files: FileRepository
    alerts: AlertRepository

    async def __aenter__(self) -> "UnitOfWork": ...

    async def __aexit__(self, exc_type, exc, tb) -> None: ...

    async def commit(self) -> None: ...

    async def rollback(self) -> None: ...

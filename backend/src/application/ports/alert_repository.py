from __future__ import annotations

from typing import Protocol

from src.domain.entities import Alert


class AlertRepository(Protocol):
    async def list(self, *, limit: int | None = None, offset: int = 0) -> list[Alert]: ...

    async def add(self, alert: Alert) -> Alert: ...

    async def delete_for_file(self, file_id: str) -> None: ...

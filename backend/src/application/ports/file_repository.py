from __future__ import annotations

from typing import Protocol

from src.domain.entities import StoredFile


class FileRepository(Protocol):
    async def list(self, *, limit: int | None = None, offset: int = 0) -> list[StoredFile]: ...

    async def get(self, file_id: str) -> StoredFile | None: ...

    async def add(self, file: StoredFile) -> StoredFile: ...

    async def update(self, file: StoredFile) -> StoredFile: ...

    async def delete(self, file_id: str) -> None: ...

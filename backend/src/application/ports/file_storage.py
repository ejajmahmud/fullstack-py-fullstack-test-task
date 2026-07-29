from __future__ import annotations

from collections.abc import AsyncIterator
from pathlib import Path
from typing import Protocol


class FileStorage(Protocol):
    async def save_stream(
        self,
        *,
        stored_name: str,
        chunks: AsyncIterator[bytes],
        max_bytes: int | None = None,
    ) -> int:
        """Stream chunks to storage and return number of bytes written.

        Implementations MUST raise FileTooLarge if the stream exceeds max_bytes
        and MUST clean up partial files on failure.
        """
        ...

    async def delete(self, stored_name: str) -> bool:
        """Delete the file. Returns True if deleted, False if it did not exist."""
        ...

    async def exists(self, stored_name: str) -> bool: ...

    def absolute_path(self, stored_name: str) -> Path:
        """Return the absolute filesystem path for the stored file (used by FileResponse)."""
        ...

    async def iter_text_lines(self, stored_name: str, *, chunk_size: int) -> AsyncIterator[str]:
        """Stream the file decoded as UTF-8 (errors='ignore'), yielding chunks."""
        ...

    async def iter_bytes(self, stored_name: str, *, chunk_size: int) -> AsyncIterator[bytes]:
        """Stream the raw bytes of the file in chunks."""
        ...

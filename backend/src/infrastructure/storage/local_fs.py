from __future__ import annotations

import asyncio
import os
from collections.abc import AsyncIterator
from pathlib import Path

from src.domain.errors import FileTooLarge


class LocalFileSystemStorage:
    """Stores files on the local filesystem with streaming I/O.

    All blocking filesystem calls are off-loaded to a worker thread to keep
    the event loop responsive.
    """

    def __init__(self, base_dir: Path) -> None:
        self._base_dir = base_dir
        self._base_dir.mkdir(parents=True, exist_ok=True)

    def absolute_path(self, stored_name: str) -> Path:
        return self._base_dir / stored_name

    async def exists(self, stored_name: str) -> bool:
        path = self.absolute_path(stored_name)
        return await asyncio.to_thread(path.is_file)

    async def delete(self, stored_name: str) -> bool:
        path = self.absolute_path(stored_name)

        def _remove() -> bool:
            try:
                os.unlink(path)
                return True
            except FileNotFoundError:
                return False

        return await asyncio.to_thread(_remove)

    async def save_stream(
        self,
        *,
        stored_name: str,
        chunks: AsyncIterator[bytes],
        max_bytes: int | None = None,
    ) -> int:
        path = self.absolute_path(stored_name)
        bytes_written = 0
        file_handle = await asyncio.to_thread(open, path, "wb")
        try:
            async for chunk in chunks:
                if not chunk:
                    continue
                bytes_written += len(chunk)
                if max_bytes is not None and bytes_written > max_bytes:
                    raise FileTooLarge(max_bytes)
                await asyncio.to_thread(file_handle.write, chunk)
        except BaseException:
            await asyncio.to_thread(file_handle.close)
            await self.delete(stored_name)
            raise
        else:
            await asyncio.to_thread(file_handle.close)
        return bytes_written

    async def iter_bytes(
        self, stored_name: str, *, chunk_size: int
    ) -> AsyncIterator[bytes]:
        path = self.absolute_path(stored_name)
        file_handle = await asyncio.to_thread(open, path, "rb")
        try:
            while True:
                chunk = await asyncio.to_thread(file_handle.read, chunk_size)
                if not chunk:
                    break
                yield chunk
        finally:
            await asyncio.to_thread(file_handle.close)

    async def iter_text_lines(
        self, stored_name: str, *, chunk_size: int
    ) -> AsyncIterator[str]:
        path = self.absolute_path(stored_name)
        file_handle = await asyncio.to_thread(
            open, path, "r", encoding="utf-8", errors="ignore", newline=""
        )
        try:
            while True:
                chunk = await asyncio.to_thread(file_handle.read, chunk_size)
                if not chunk:
                    break
                yield chunk
        finally:
            await asyncio.to_thread(file_handle.close)

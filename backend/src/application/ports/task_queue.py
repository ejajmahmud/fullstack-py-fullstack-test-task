from __future__ import annotations

from typing import Protocol


class TaskQueue(Protocol):
    def enqueue_process_file(self, file_id: str) -> None: ...

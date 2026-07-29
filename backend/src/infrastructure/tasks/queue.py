from __future__ import annotations

from src.infrastructure.tasks.celery_app import celery_app


_PROCESS_FILE_TASK = "src.infrastructure.tasks.process_file"


class CeleryTaskQueue:
    def enqueue_process_file(self, file_id: str) -> None:
        celery_app.send_task(_PROCESS_FILE_TASK, args=[file_id])

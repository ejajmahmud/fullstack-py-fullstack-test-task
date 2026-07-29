from __future__ import annotations

from celery import Celery

from src.core.config import get_settings


def create_celery_app() -> Celery:
    settings = get_settings()
    app = Celery(
        "file_tasks",
        broker=settings.REDIS_URL,
        backend=settings.REDIS_URL,
    )
    app.conf.task_acks_late = True
    app.conf.worker_prefetch_multiplier = 1
    app.autodiscover_tasks(packages=["src.infrastructure.tasks"])
    return app


celery_app = create_celery_app()


import src.infrastructure.tasks.handlers  # noqa: E402,F401  (register tasks)

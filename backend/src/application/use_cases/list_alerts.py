from __future__ import annotations

from src.application.ports.unit_of_work import UnitOfWork
from src.domain.entities import Alert


class ListAlertsUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, *, limit: int | None = None, offset: int = 0) -> list[Alert]:
        async with self._uow as uow:
            return await uow.alerts.list(limit=limit, offset=offset)
